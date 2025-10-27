# Start from the official Airflow image you are already using
FROM apache/airflow:3.0.0

# Switch to the root user to install packages
USER root

# --- NEW SECTION ---
# Install system-level build tools.
# 'build-essential' includes C/C++ compilers (like gcc)
# 'python3-dev' includes the Python header files
# These are required to compile packages like pandas, numpy, etc.
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        python3-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*
# --- END NEW SECTION ---

# --- UPDATED ---
# Switch back to the default airflow user *before* running pip
# This is required by the base image's best practices
USER airflow
# --- END UPDATED ---

# Copy your new requirements file into the image
# This path is relative to the Dockerfile's location
COPY requirements.txt /requirements.txt

# Install the Python packages
# This command is now correctly run as the 'airflow' user
RUN pip install --no-cache-dir -r /requirements.txt