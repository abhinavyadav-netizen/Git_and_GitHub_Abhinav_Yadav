# Git_and_GitHub_Abhinav_Yadav

**Name:** Abhinav Yadav

**GitHub:** https://github.com/abhinavyadav-netizen/Git_and_GitHub_Abhinav_Yadav

DevOps assignment: Git workflow with a Flask project (SSH, branching, merging, conflicts, reset, rebase).

## Branches

| Branch | Purpose |
|--------|---------|
| `main` | Final code |
| `abhinavyadav-netizen` | Task 1: Flask project files |
| `abhinavyadav-netizen_new` | Task 2: updated `data.json` for `/api` |
| `master_1` | Task 3: To-Do page, Task 4: Item ID / UUID / Hash fields |
| `master_2` | Task 3: `/submittodoitem` POST route (MongoDB) |

## Routes

| Route | What it does |
|-------|--------------|
| `GET /api` | JSON list from `data.json` |
| `GET /` | Form (name, email) saved to MongoDB Atlas |
| `GET /todo` | To-Do page (Item Name, Item Description, Item ID, Item UUID, Item Hash) |
| `POST /submittodoitem` | Saves `itemName` and `itemDescription` in MongoDB (`todo_items` collection) |

## How to run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # put your MongoDB Atlas connection string in MONGO_URI
python3 app.py            # http://localhost:5000
```

Documentation with all commands and screenshots: `Git_and_GitHub_Abhinav_Yadav.docx`
