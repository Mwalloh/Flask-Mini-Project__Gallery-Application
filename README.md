# FLASK MINI PROJECT

## DESCRIPTION  
This is a **Flask** mini application that fetches data from the **Unsplash API**  and displays images dynamically.

## INSTRUCTIONS
1. Visit the official [Unsplush]( https://unsplash.com/developers) website.
2. Create an account and register a new application.
3. Obtain your **ACCESS_KEY**
4. Fork the repository.
5. Clone the repository :

    ```bash
    git clone git@github.com:Mwalloh/Flask-Mini-Project__Gallery-Application.git
    ```

6. Store the key in a Python file named **secret_keys.py** which should be in a directory named **keys**, by assigning the key as a string to a variable named **_access_key_**
7. Create a virtual environment :

    ```bash
    python3 -m venv my_venv
    ```
8. Activate the virtual environment :

    ```bash
    source my_venv/bin/activate
    ```

9. Install dependencies :

    ```bash
    pip install Flask

    pip install requests
    ```

10. Run the application :

    ```bash
    python3 app.py
    ```

11. Open the local host in the browser.

## PROJECT STRUCTURE

   ```
    ├── 📁 static
    │       └── 🎨 styles.css
    ├── 📁 templates
    │       ├── 🌐 gallery.html
    │       └── 🌐 index.html
    ├── ⚙️ .gitignore
    |- 📝 README.md
    └── 🐍 app.py
```

## TECH STACK
* **HTML**
* **CSS**
* **Python** - _Flask_

## AUTHOR
**Jim Mwalloh**

## LICENSE  
This project is under the **_MIT License_**.
