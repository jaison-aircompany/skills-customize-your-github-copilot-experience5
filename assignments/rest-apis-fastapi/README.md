# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API using FastAPI and learn how to create endpoints, validate request data, and return appropriate HTTP responses.

## 📝 Tasks

### 🛠️	Create Core API Endpoints

#### Description
Set up a FastAPI application for managing a simple list of books. Implement endpoints to list all books and add a new book.

#### Requirements
Completed program should:

- Create a FastAPI app instance
- Implement `GET /books` to return all books
- Implement `POST /books` to add a new book with `id`, `title`, and `author`
- Return JSON responses for both endpoints


### 🛠️	Add Lookup and Delete Routes

#### Description
Extend your API by allowing users to fetch a single book by its ID and delete a book by its ID.

#### Requirements
Completed program should:

- Implement `GET /books/{book_id}` to return one book by ID
- Return a 404 error if the requested book does not exist
- Implement `DELETE /books/{book_id}` to remove a book
- Return a clear confirmation message when a book is deleted


### 🛠️	Improve Validation and Status Codes

#### Description
Use Pydantic models and proper status codes so the API behavior is predictable and standards-compliant.

#### Requirements
Completed program should:

- Use a Pydantic model for validating incoming book data
- Return status code 201 for successful creation
- Return status code 404 when a book is not found
- Include at least one custom error detail message in responses
