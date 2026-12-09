# Container Documentation

## Why does the app run in a container?

Our PyPython application runs in a Docker container to provide a consistent and isolated environment. This ensures that the application uses the same Python version and dependencies on every computer. Team members can run the application without manually installing Python or its dependencies. It also makes the application easier to distribute and reduces environment-related problems.

## Which base image do we use and why?

We use `python:3.12-slim` as our base image. It provides Python 3.12 in a lightweight Linux environment. The slim version contains fewer unnecessary packages, which helps reduce the image size. Specifying Python 3.12 instead of using the latest tag also improves consistency between builds.

## What does each step in our Dockerfile achieve?

The base image provides the Python runtime required by our application.

The working directory is set to `/app` to keep the application files organized inside the container.

The `requirements.txt` file is copied before the application source code. This allows Docker to reuse the dependency installation layer when only the source code changes.

The required Python packages are installed using pip. Disabling the pip cache avoids storing unnecessary installation files in the image.

The remaining project files are then copied into the container so that the application can run.

Port 8000 is declared as the port used by the application inside the container.

Finally, Uvicorn starts the FastAPI application. Binding to `0.0.0.0` allows the application to be accessed from outside the container when the port is published. The application listens on port 8000.