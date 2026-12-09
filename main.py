from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def user_info(first_name: str, last_name: str = "Don"):
    full_name = first_name.title() + " " + last_name.title()
    return {"full_name": full_name}

''' comments: first, we import the FastAPI class from the fastapi module. 
Then, we create an instance of the FastAPI class and assign it to the variable app. 
This instance will be used to define our API endpoints.
@ is a decorator that is used to define a route for the API.
The @app.get("/") decorator specifies that this function will handle GET requests to the root URL ("/") of the API.
then, we define the user_info function, which takes two parameters: first_name and last_name.
'''