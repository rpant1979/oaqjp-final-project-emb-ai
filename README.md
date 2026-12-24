# Repository for Final project
https://github.com/rpant1979/oaqjp-final-project-emb-ai.git

## Overview

Web based tool for emotion detection
## Features

User enters the text, an gets detected emotion 
## Technology Stack
Python Flask


## Installation

### Prerequisites

- Python 3
- Git

### Clone the Repository

```bash
git clone https://github.com/rpant1979/oaqjp-final-project-emb-ai.git

cd oaqjp-final-project-emb-ai
```

### Install Dependencies

```bash
python3 -m pip install flask requests pylint
```

## Running the Application

Start the Flask application:

```bash
flask --app server run --debug
```
application available at http://localhost:5000
## Example

### Input

```text
I am very happy with my achievements today.
```

### Expected Output

The application returns emotion scores for:

- Anger
- Disgust
- Fear
- Joy
- Sadness
- dominent_emotion

The dominant_emotion is expected to be Joy.

Actual scores depend on the emotion detection service.

## Unit Testing

```bash
python3 -m unittest test_emotion_detection.py
```

The test cases verify the emotion detection behavior
for different input sentences.

## Static Code Analysis
Run:

```bash
pylint server.py
```


## Error Handling

The application includes error handling for blank inputs.

For example:

- Empty text input will produce " Invalid text! Please try again!."

## Author

**Rajendra Pant**

GitHub: https://github.com/rpant1979

## Acknowledgments

course on Coursera.
IBM Developer Skills Network.

## License
TBD