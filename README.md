# AI CS Quiz Generator

A command-line quiz application built with Python that generates Computer Science multiple-choice questions using the Gemini API.

## Features

* AI-generated quiz questions
* Covers multiple CS subjects:

  * Data Structures & Algorithms (DSA)
  * Operating Systems (OS)
  * Computer Networks (CN)
  * Database Management Systems (DBMS)
  * Object-Oriented Programming (OOP)
  * Artificial Intelligence (AI)
* Multiple-choice questions with 4 options
* Instant answer checking
* Explanation for every question
* Score tracking
* Secure API key management using `.env`

## Tech Stack

* Python
* Google Gemini API
* python-dotenv
* JSON

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
```

Install dependencies:

```bash
pip install google-genai python-dotenv
```

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Run the application:

```bash
python main.py
```

## Sample

```
Q. Which data structure uses FIFO?

1. Stack
2. Queue
3. Tree
4. Graph

Enter Correct Option Number: 2

Correct Answer!

Explanation:
A queue follows the First-In-First-Out principle.
```

## License

This project is licensed under the MIT License.
