"""
TUI is short for Text-User Interface. This module is responsible for communicating with the user.
The functions in this module will display information to the user and/or retrieve a response from the user.
Each function in this module should utilise any parameters and perform user input/output.
A function may also need to format and/or structure a response e.g. return a list, tuple, etc.
Any errors or invalid inputs should be handled appropriately.
Please note that you do not need to read the data file or perform any other such processing in this module.
"""

from typing import List, Dict, Any, Optional

# Menu constants
MENU_VIEW = 'A'
MENU_VISUALISE = 'B'
MENU_EXPORT = 'C'
MENU_EXIT = 'X'

VIEW_REVIEWS = 'A'
VIEW_COUNT = 'B'
VIEW_AVERAGE = 'C'
VIEW_BY_LOCATION = 'D'

VIS_PARKS = 'A'
VIS_LOCATIONS = 'B'
VIS_MONTHS = 'C'

EXPORT_TXT = 'A'
EXPORT_CSV = 'B'
EXPORT_JSON = 'C'


def display_title() -> None:
    """Display the program title banner."""
    title = "Disneyland Review Analyser"
    dashes = "-" * len(title)
    print(f"\n{dashes}")
    print(title)
    print(f"{dashes}\n")


def main_menu() -> str:
    """Display main menu and get user choice."""
    print("Please enter the letter which corresponds with your desired menu choice:")
    print("[A] View Data")
    print("[B] Visualise Data")
    print("[C] Export Data")
    print("[X] Exit")
    choice = input("\nEnter your choice: ").strip()
    
    if choice.upper() in [MENU_VIEW, MENU_VISUALISE, MENU_EXPORT, MENU_EXIT]:
        if choice.upper() == MENU_VIEW:
            print("You have chosen option A - View Data\n")
        elif choice.upper() == MENU_VISUALISE:
            print("You have chosen option B - Visualise Data\n")
        elif choice.upper() == MENU_EXPORT:
            print("You have chosen option C - Export Data\n")
        elif choice.upper() == MENU_EXIT:
            print("You have chosen option X - Exit\n")
    
    return choice


def view_data_submenu() -> str:
    """Display View Data sub-menu and get user choice."""
    print("Please enter one of the following options:")
    print("[A] View Reviews by Park")
    print("[B] Number of Reviews by Park and Reviewer Location")
    print("[C] Average Score per Park by Year")
    print("[D] Average Score per Park by Reviewer Location")
    print("[X] Return to Main Menu")
    choice = input("\nEnter your choice: ").strip()
    
    if choice.upper() in [VIEW_REVIEWS, VIEW_COUNT, VIEW_AVERAGE, VIEW_BY_LOCATION, MENU_EXIT]:
        if choice.upper() == VIEW_REVIEWS:
            print("You have chosen option A - View Reviews by Park\n")
        elif choice.upper() == VIEW_COUNT:
            print("You have chosen option B - Number of Reviews by Park and Reviewer Location\n")
        elif choice.upper() == VIEW_AVERAGE:
            print("You have chosen option C - Average Score per Park by Year\n")
        elif choice.upper() == VIEW_BY_LOCATION:
            print("You have chosen option D - Average Score per Park by Reviewer Location\n")
        elif choice.upper() == MENU_EXIT:
            print("Returning to Main Menu\n")
    
    return choice


def visualise_data_submenu() -> str:
    """Display Visualise Data sub-menu and get user choice."""
    print("Please enter one of the following options:")
    print("[A] Most reviewed Parks")
    print("[B] Park Ranking by Nationality")
    print("[C] Most Popular Month by Park")
    print("[X] Return to Main Menu")
    choice = input("\nEnter your choice: ").strip()
    
    if choice.upper() in [VIS_PARKS, VIS_LOCATIONS, VIS_MONTHS, MENU_EXIT]:
        if choice.upper() == VIS_PARKS:
            print("You have chosen option A - Most reviewed Parks\n")
        elif choice.upper() == VIS_LOCATIONS:
            print("You have chosen option B - Park Ranking by Nationality\n")
        elif choice.upper() == VIS_MONTHS:
            print("You have chosen option C - Most Popular Month by Park\n")
        elif choice.upper() == MENU_EXIT:
            print("Returning to Main Menu\n")
    
    return choice


def export_data_submenu() -> str:
    """Display Export Data sub-menu and get user choice."""
    print("Please enter one of the following options:")
    print("[A] Export as TXT")
    print("[B] Export as CSV")
    print("[C] Export as JSON")
    print("[X] Return to Main Menu")
    choice = input("\nEnter your choice: ").strip()
    
    if choice.upper() in [EXPORT_TXT, EXPORT_CSV, EXPORT_JSON, MENU_EXIT]:
        if choice.upper() == EXPORT_TXT:
            print("You have chosen option A - Export as TXT\n")
        elif choice.upper() == EXPORT_CSV:
            print("You have chosen option B - Export as CSV\n")
        elif choice.upper() == EXPORT_JSON:
            print("You have chosen option C - Export as JSON\n")
        elif choice.upper() == MENU_EXIT:
            print("Returning to Main Menu\n")
    
    return choice


def display_invalid_choice() -> None:
    """Display invalid choice message."""
    print("Invalid choice! Please enter a valid option.\n")


def display_exit_message() -> None:
    """Display exit message."""
    print("Thank you for using Disneyland Review Analyser. Goodbye!\n")


def get_park_input(data: List[Dict[str, Any]]) -> Optional[str]:
    """Get park name from user with validation loop."""
    parks = get_unique_parks(data)
    
    while True:
        print("Available parks:")
        for i, park in enumerate(parks, 1):
            print(f"  {i}. {park}")
        
        park_input = input("\nEnter park name (or X to cancel): ").strip()
        
        if park_input.upper() == 'X':
            return None
        
        # Case-insensitive matching
        for park in parks:
            if park.lower() == park_input.lower():
                return park
        
        print(f"Park '{park_input}' not found. Please try again.\n")


def get_location_input() -> str:
    """Get reviewer location from user."""
    location = input("Enter reviewer location: ").strip()
    return location


def get_year_input() -> str:
    """Get year from user with validation."""
    while True:
        try:
            year = input("Enter year (YYYY): ").strip()
            if len(year) == 4 and year.isdigit():
                return year
            else:
                print("Invalid year format. Please enter YYYY.\n")
        except ValueError:
            print("Invalid input. Please enter a valid year.\n")


def get_unique_parks(data: List[Dict[str, Any]]) -> List[str]:
    """Extract unique park names from data."""
    parks = set()
    for row in data:
        park = row.get('Branch', '').strip()
        if park:
            parks.add(park)
    return sorted(list(parks))


def display_reviews(reviews: List[Dict[str, Any]], park: str) -> None:
    """Display all reviews for a given park."""
    if not reviews:
        print(f"No reviews found for park: {park}\n")
        return
    
    print(f"\n{'=' * 80}")
    print(f"Reviews for {park}")
    print(f"{'=' * 80}\n")
    
    for review in reviews:
        print(f"Review ID: {review.get('Review_ID', 'N/A')}")
        print(f"Rating: {review.get('Rating', 'N/A')}/5")
        print(f"Date: {review.get('Year_Month', 'N/A')}")
        print(f"Reviewer Location: {review.get('Reviewer_Location', 'N/A')}")
        print("-" * 80)
    
    print()


def display_review_count(count: int, park: str, location: str) -> None:
    """Display number of reviews for a park and location."""
    print(f"\nNumber of reviews for {park} from {location}: {count}\n")


def display_average_rating(avg_rating: Optional[float], park: str, year: str) -> None:
    """Display average rating for a park and year."""
    if avg_rating is None:
        print(f"\nNo reviews found for {park} in {year}.\n")
    else:
        print(f"\nAverage rating for {park} in {year}: {avg_rating:.2f}\n")


def display_average_by_park_location(results: Dict[str, Dict[str, float]]) -> None:
    """Display average score by park and location."""
    print(f"\n{'=' * 100}")
    print("Average Score per Park by Reviewer Location")
    print(f"{'=' * 100}\n")
    
    for park, locations in results.items():
        print(f"\n{park}:")
        print("-" * 100)
        for location, avg_score in sorted(locations.items()):
            print(f"  {location}: {avg_score:.2f}")
    
    print()


