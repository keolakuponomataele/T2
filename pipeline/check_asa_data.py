import requests

base_url = "https://app.americansocceranalysis.com/api/v1/mlsnp/"

def check_teams_data(endpoint):
    """
    checks to see if we can read the data from the ASA API
    """
    response = requests.get(base_url + endpoint, timeout=30)  # Set a timeout for the request in seconds

    response.raise_for_status()  # Raise an exception if the request was unsuccessful

    return response.json()

data = check_teams_data("teams")

print(len(data))
print(data[0])  # Print the first item in the data to verify its structure