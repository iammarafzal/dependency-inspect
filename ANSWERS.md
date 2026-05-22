# ANSWER.md

### 1. How to run
1. Clone the repo and open it in your terminal.
2. Set up and activate a virtual environment:
   * **Mac/Linux:** `python -m venv venv && source venv/bin/activate`
   * **Windows:** `python -m venv venv && venv\Scripts\activate`
3. Install the dependencies: `pip install -r requirements.txt` (just lightweight `Flask` and `requests`).
4. Run the app: `python app.py` and open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. No API keys or extra configurations needed!

---

### 2. Stack choice
I chose **Flask (Python)** for this project, and there are two big reasons why:
* First, I absolutely love Python. I'm deeply interested in Artificial Intelligence and Machine Learning, which is why I started my programming journey with Python in the first place. Over time, I’ve built a solid foundation in Flask, and it felt like the perfect fit here. It allowed me to spin up a single-purpose web app quickly without any bloated boilerplate. Plus, Python’s `requests` library makes catching API errors and setting network timeouts incredibly straightforward and readable.
* **What would have been a worse choice?** Building this as a pure client-side frontend app (like React or Vanilla JS hosted on GitHub Pages). Making direct browser requests to the npm registry instantly triggers annoying CORS blocks. On top of that, handling errors completely on the frontend means if the API fails or slows down, raw errors usually just dump into the browser console. Using a Flask backend allows me to intercept timeouts and validate package names safely on the server before anything even tries to load on the screen.

---

### 3. One real edge case
* **The Edge Case:** Network Latency / API Hanging (Timeout).
* **Location in Code:** `app.py`, Line 30 (the `timeout=6.0` parameter) and Lines 64–66 (the `except requests.exceptions.Timeout:` block).
* **Explanation:** Public registries occasionally experience lag. Without a strict timeout limit, the HTTP request can hang indefinitely, leaving the user staring at a frozen, infinite loading screen. I set a hard 6-second boundary. If the registry doesn't respond in time, my code catches the timeout exception and gracefully redirects the user back to the home page with a clear message: *"The npm Registry took too long to respond."*

---

### 4. AI usage
* **Tool Used:** Gemini
* **What I asked:** *"Give me a robust Regular Expression for validating official npm package names including scoped variants."*
* **What it gave me:** The regex pattern: `^(@[a-z0-9-~][a-z0-9-._~]*/)?[a-z0-9-._~]+$`
* **What I changed & why:** The AI gave me the raw regex, but I modified my code to run `.strip().lower()` on the user's input right before running the match. I did this because npm package names are strictly lowercase, and if a user accidentally types a capital letter or leaves a trailing space, the regex would reject it even if the package name was technically correct. 

---

### 5. Honest gap
* **The Gap:** Right now, the app only shows a single tier of dependencies. It accurately maps the direct libraries a package needs, but it doesn't scan deeper into the "dependencies of dependencies."
* **How I'd fix it with another day:** Given another 24 hours, I would write a recursive function in Python to crawl down the nested dependencies (up to a limit of 3 levels deep) to build a complete visual tree map, and cache the results locally so the app stays fast without hitting public rate limits.