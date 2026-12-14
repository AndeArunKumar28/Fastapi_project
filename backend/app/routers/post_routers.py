from fastapi import APIRouter, Depends, HTTPException, status
from app.database.database import get_db
from app.models import posts
from app.schemas.post_schemas import Post
from sqlalchemy.orm import Session

router=APIRouter(prefix="/v1",tags=["Posts"])

@router.post("/createpost/",status_code=201)
def create_post(post : Post, db : Session = Depends(get_db)):
    new_post=posts.Posts(**post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get("/posts/")
def get_posts(db : Session = Depends(get_db)):
    get_all_posts = db.query(posts.Posts).all()
    return get_all_posts

@router.get("/posts/{id}")
def get_posts_id(id : str, db : Session = Depends(get_db)):
    get_posts_by_id = db.query(posts.Posts).filter(posts.Posts.id==id).first()
    if not get_posts_by_id:
        raise HTTPException(status_code=404,detail=f"post {id} not found")
    return get_posts_by_id

@router.put("/update-post/")
def update_post(id : str, post: Post, db : Session = Depends(get_db)):
    update_post_by_id = db.query(posts.Posts).filter(posts.Posts.id==id).first()
    if not update_post_by_id:
        raise HTTPException(status_code=404,detail=f"post {id} not found")
    for key,value in post.model_dump().items():
        setattr(update_post_by_id,key,value)
    db.commit()
    db.refresh(update_post_by_id)
    return update_post_by_id

@router.delete("/delete-post/")
def delete_post(id : str, db : Session = Depends(get_db)):
    delete_post_by_id=db.query(posts.Posts).filter(posts.Posts.id==id).first()
    if not delete_post_by_id:
        raise HTTPException(status_code=404, detail=f"post {id} not found")
    db.delete(delete_post_by_id)
    db.commit()
    return {"message": "post deleted successfully!!"}