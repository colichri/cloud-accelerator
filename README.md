Colin Christ

# cloud-accelerator

Repo for STACKIT cloud accelerator programme examination.

Create a RESTful web service to let a user book tickets for a dedicated event.

## How to run the service

It is assumed that `fastapi` and `uvicorn` are installed via pip on your machine.

Change directory to where the `main.py` is located.
Execute the command `uvicorn main:app --reload` to start the service.

You may now access the service on your localhost via [http://127.0.0.1:8000] or the IP address provided by the terminal.

## Example requests

FastAPI comes with Swagger pre-installed which might be more convenient to use than the CLI.
You may access the Web UI by adding `/docs` to the localhost address of the already running service, e.g. [http://127.0.0.1:8000/docs].

## Shutting down the service

Simply hit `Control+C` in your terminal window to terminate the service.
