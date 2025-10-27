import time
import random 

def read_yaml_config():
    time.sleep(2)
    print("Extract YAML config...")

def read_csv_data():
    time.sleep(2)
    print("Extract CSV data...")

def pushing_data_to_db():
    time.sleep(2)
    print("Load data to database...")

def load_data():
    time.sleep(2)
    print("load data to database")

def load_yaml():
    time.sleep(2)
    print("load yaml config")

def consolidate_fragemented_rows():
    extra_seconds = random.randint(1, 8)
    time_sleep = 8 + extra_seconds
    time.sleep(time_sleep)
    print("transform")

def expand_nested_data():
    extra_seconds = random.randint(1, 8)
    time_sleep = 10 + extra_seconds
    time.sleep(time_sleep)
    print("expand nested data")

def clean_and_normalised_data():
    extra_seconds = random.randint(2, 8)
    time_sleep = 9 + extra_seconds
    time.sleep(time_sleep)
    print("clean and normalised data")

def auto_label():
    extra_seconds = random.randint(1, 8)
    time_sleep = 12 + extra_seconds
    time.sleep(time_sleep)
    print("auto label the data")

def extract_data():
    time.sleep(2)
    print("extract data")