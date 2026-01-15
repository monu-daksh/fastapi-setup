from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate, PostResponse

app = FastAPI()

text_posts = {
    1: {
        "title": "First Post",
        "content": "This is the first cool test post"
    },
    2: {
        "title": "Second Post",
        "content": "Learning Python and NumPy step by step"
    },
    3: {
        "title": "Third Post",
        "content": "Understanding FastAPI in a simple way"
    },
    4: {
        "title": "Fourth Post",
        "content": "How embeddings work in AI systems"
    },
    5: {
        "title": "Fifth Post",
        "content": "Vector databases make search super fast"
    },
    6: {
        "title": "Sixth Post",
        "content": "TF-IDF and SVD explained in easy language"
    },
    7: {
        "title": "Seventh Post",
        "content": "Why RAG is powerful for chatbots"
    },
    8: {
        "title": "Eighth Post",
        "content": "Chunking documents improves accuracy"
    },
    9: {
        "title": "Ninth Post",
        "content": "SentenceTransformers are industry standard"
    },
    10: {
        "title": "Tenth Post",
        "content": "Building an HR chatbot using FastAPI"
    }
}




@app.get("/posts")
def get_posts(limit:int = None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_post(id:int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found!")
    return text_posts[id]

@app.post("/posts")
def create_post(post:PostCreate):
     new_post = {"title":post.title, "content":post.content}
     text_posts[max(text_posts.keys()) +1] = new_post
     return new_post
    


