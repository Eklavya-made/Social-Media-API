from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session
from . import models
from .database import engine,get_db
from .routers import post,user,login,vote

models.Base.metadata.create_all(bind=engine)

app=FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message":"welcom to backend"}

@app.get("/sqlalchemy")
def test_post(db:Session = Depends(get_db)):
    posts=db.query(models.Post).all()
    print(posts)
    return {"status": posts}

app.include_router(post.router)
app.include_router(user.router)
app.include_router(login.router)
app.include_router(vote.router)














































# my_posts = [{"title": "this is the title 1", "content": "this is content 1", "id":1},
#             {"title": "this is the title 2", "content": "this is content 2","id":2}]

# def giveid(id):
#     for p in my_posts:
#         if p['id']==id:
#             return p
            
# def find_index_post(id):
#     for i,p in enumerate(my_posts):
#         if p["id"]==id:
#             return i




# @app.get("/posts")
# def get_posts(db:Session = Depends(get_db),response_model=List[schemas.Post]):
#     # cursor.execute("""
#     #                 Select * From posts
#     #                 """)
#     # posts=cursor.fetchall()
#     posts=db.query(models.Post).all()
#     return {"data":posts}

# @app.post("/posts",status_code=status.HTTP_201_CREATED)
# def new_posts(post: schemas.PostCreate,db:Session = Depends(get_db),response_model=schemas.Post):
#     # cursor.execute("""
#     #                 INSERT INTO posts (title,content,published) VALUES (%s,%s,%s) RETURNING *
#     #                 """,(post.title,post.content,post.published))
#     # post_dict=post.dict()
#     # post_dict['id']=randrange(0,100000)
#     # my_posts.append(post_dict)
#     # new_post=cursor.fetchone()
#     # conn.commit()
#     new_post=models.Post(**post.dict())
#     db.add(new_post)
#     db.commit()
#     db.refresh(new_post)
#     return {"data": new_post}

# @app.get("/posts/latest")
# def get_latest():
#     post=my_posts[len(my_posts)-1]
#     return {"detail": post}

# @app.get("/posts/{id}")
# def find_post(id: int,response:Response):

#     post=giveid(id)
#     if not post:
#         response.status_code=status.HTTP_404_NOT_FOUND
#         return {"message": f"post with id: {id} was not found"}
#     return {"post_detail": post}

# @app.get("/posts/{id}")
# def find_post(id: int,db:Session = Depends(get_db)):
#     # cursor.execute("""
#     #                 SELECT * FROM posts Where id = %s """,str(id))

#     # post=cursor.fetchone()   
#     # print(test_post)        
#     # post = giveid(id)
#     post=db.query(models.Post).filter(models.Post.id == id).first()
#     if not post:
#         raise HTTPException(status_code=404, detail=f"post with id: {id} was not found")
#     return {"post_detail": post}

# @app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
# def delete_post(id: int,db:Session = Depends(get_db)):
#     # cursor.execute("""
#     #                 DELETE FROM posts Where id = %s RETURNING * """,str(id))
#     # # index= find_index_post(id)
#     # delete_post=cursor.fetchone()
#     # conn.commit()
#     post=db.query(models.Post).filter(models.Post.id == id)
#     if post.first()==None:
#         raise HTTPException(status_code=404, detail=f"post with id: {id} was not found")
    
#     post.delete(synchronize_session=False)
#     db.commit()
#     # my_posts.pop(index)
#     return Response(status_code=status.HTTP_204_NO_CONTENT)

# @app.put("/posts/{id}")
# def update_post(id: int,updated_post:schemas.PostCreate,db:Session = Depends(get_db)):
#     # cursor.execute("""UPDATE posts SET title = %s ,content=%s,published=%s Where id = %s RETURNING *""",
#     #                (post.title,post.content,post.published,str(id)))
    
#     # update_post=cursor.fetchone()
#     # conn.commit()
#     # index= find_index_post(id)
#     # print(type(post))
#     post_query=db.query(models.Post).filter(models.Post.id == id)
#     post=post_query.first()
#     if post==None:
#         raise HTTPException(status_code=404, detail=f"post with id: {id} was not found")
    
#     # post_dict=post.dict()
#     # post_dict['id']=id
#     # my_posts[index]=post_dict
#     post_query.update(updated_post.dict(),synchronize_session=False)
#     db.commit()
#     return {'data': post_query.first()}

# @app.post("/users",status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
# def create_user(user: schemas.UserCreate,db:Session = Depends(get_db)):

#     hashed_password=utils.hash(user.password)
#     user.password=hashed_password

#     new_user=models.User(**user.dict())
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# @app.get("/users/{id}")
# def get_user(id: int,db:Session = Depends(get_db),response_model=schemas.UserOut):
#     user = db.query(models.User).filter(models.User.id==id).first()
#     if not user:
#         raise HTTPException(status_code=404, detail=f"post with id: {id} was not found")
    
#     return user
    