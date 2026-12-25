import requests

try:
    #step 01: take a input from user
    user_id = int(input("enter user id: "))

    #step 2: Send the api Request
    url = f"https://jsonplaceholder.typicode.com/posts/{user_id}"

    response = requests.get(url, timeout=10)

    #check http request
    response.raise_for_status()
    #step 4: conver jSON response to Python dictionary
    data = response.json()
    #step 5: Display information
    print("Post Title:", data["title"])
    print("Post Body:", data["body"])
    print("Post ID:", data["id"])
except ValueError:
    print("Please enter a valid integer")
except requests.exceptions.HTTPError:
    print("HTTP error! The server could not fulfill the request.")

except requests.exceptions.RequestException:
    print("Network or request error occurred.")






