
import json
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

USERS_FILE = os.path.join(
    BASE_DIR,
    "datasets",
    "users.json"
)

TRANSACTIONS_FILE = os.path.join(
    BASE_DIR,
    "datasets",
    "transactions.json"
)

SCHEDULES_FILE = os.path.join(
    BASE_DIR,
    "datasets",
    "schedules.json"
)


# ---------------------------------------------------
# USERS
# ---------------------------------------------------

def load_users():

    with open(USERS_FILE, "r") as file:
        return json.load(file)


def save_users(data):

    with open(USERS_FILE, "w") as file:
        json.dump(data, file, indent=4)


# ---------------------------------------------------
# TRANSACTIONS
# ---------------------------------------------------

def load_transactions():

    with open(TRANSACTIONS_FILE, "r") as file:
        return json.load(file)


def save_transactions(data):

    with open(TRANSACTIONS_FILE, "w") as file:
        json.dump(data, file, indent=4)


# ---------------------------------------------------
# SCHEDULES
# ---------------------------------------------------

def load_schedules():

    with open(SCHEDULES_FILE, "r") as file:
        return json.load(file)


def save_schedules(data):

    with open(SCHEDULES_FILE, "w") as file:
        json.dump(data, file, indent=4)

