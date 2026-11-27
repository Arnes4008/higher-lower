from instagram_users_data import data
from art import logo, vs
import random

print(logo)
consent_play = input("Welcome to the game Higher lower!\nAre you ready to start? 'y' or 'n':  ").lower()
while consent_play != 'y' and consent_play != 'n':
    consent_play = input("Please enter 'y' or 'n':  ")
current_score = 0
wrong = 0
against = {
        'name': 'Gigi Hadid',
        'follower_count': 54,
        'description': 'Model',
        'country': 'United States'
    }
if consent_play == 'y':
    while wrong == 0:
        compare = against
        against = random.choice(data)
        if compare == against:
            against = random.choice(data)
        print(f"Compare A: {compare["name"]}, {compare["description"]}, {compare["country"]}.")
        print(vs)
        print(f"Against B: {against["name"]}, {against["description"]}, {against["country"]}.")
        who_more = input("Who has more followers? Type 'A' or 'B': ").lower()
        if who_more == 'a' and compare["follower_count"] > against["follower_count"]:
            current_score += 1
            print(f"You're right! Current score: {current_score}.")
        elif who_more == 'a' and compare["follower_count"] < against["follower_count"]:
            print(f"Sorry, that's wrong. Final score: {current_score}")
            wrong += 1
        elif who_more == 'b' and compare["follower_count"] < against["follower_count"]:
            current_score += 1
            print(f"You're right! Current score: {current_score}.")
        elif who_more == 'b' and compare["follower_count"] > against["follower_count"]:
            print(f"Sorry, that's wrong. Final score: {current_score}")
            wrong += 1
elif consent_play == 'n':
    print("We are waiting for you again!")