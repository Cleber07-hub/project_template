"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualising information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualisation should be done in the module 'visual'
"""

import tui
import process
import visual
from typing import List, Dict, Any


def main() -> None:
    """Main program flow for Disneyland Review Analyser."""
    # Display title banner
    tui.display_title()
    
    # Load data
    data = process.load_data()
    if data is None:
        return
    
    # Main menu loop
    while True:
        choice = tui.main_menu()
        
        if choice.upper() == tui.MENU_VIEW:
            view_data_menu(data)
        elif choice.upper() == tui.MENU_VISUALISE:
            visualise_data_menu(data)
        elif choice.upper() == tui.MENU_EXPORT:
            export_data_menu(data)
        elif choice.upper() == tui.MENU_EXIT:
            tui.display_exit_message()
            break
        else:
            tui.display_invalid_choice()


def view_data_menu(data: List[Dict[str, Any]]) -> None:
    """Handle View Data sub-menu."""
    while True:
        choice = tui.view_data_submenu()
        
        if choice.upper() == tui.VIEW_REVIEWS:
            # View reviews by park
            park = tui.get_park_input(data)
            if park:
                reviews = process.get_reviews_by_park(data, park)
                tui.display_reviews(reviews, park)
        
        elif choice.upper() == tui.VIEW_COUNT:
            # Number of reviews by park and location
            park = tui.get_park_input(data)
            if park:
                location = tui.get_location_input()
                count = process.count_reviews_by_park_and_location(data, park, location)
                tui.display_review_count(count, park, location)
        
        elif choice.upper() == tui.VIEW_AVERAGE:
            # Average rating by park and year
            park = tui.get_park_input(data)
            if park:
                year = tui.get_year_input()
                avg_rating = process.get_average_rating_by_park_year(data, park, year)
                tui.display_average_rating(avg_rating, park, year)
        
        elif choice.upper() == tui.VIEW_BY_LOCATION:
            # Average score per park by location
            results = process.get_average_score_by_park_location(data)
            tui.display_average_by_park_location(results)
        
        elif choice.upper() == tui.MENU_EXIT:
            break
        
        else:
            tui.display_invalid_choice()


def visualise_data_menu(data: List[Dict[str, Any]]) -> None:
    """Handle Visualise Data sub-menu."""
    while True:
        choice = tui.visualise_data_submenu()
        
        if choice.upper() == tui.VIS_PARKS:
            # Pie chart of reviews per park
            visual.pie_chart_reviews_by_park(data)
        
        elif choice.upper() == tui.VIS_LOCATIONS:
            # Bar chart of top 10 locations by average rating
            park = tui.get_park_input(data)
            if park:
                visual.bar_chart_top_locations(data, park)
        
        elif choice.upper() == tui.VIS_MONTHS:
            # Bar chart of average rating by month
            park = tui.get_park_input(data)
            if park:
                visual.bar_chart_monthly_ratings(data, park)
        
        elif choice.upper() == tui.MENU_EXIT:
            break
        
        else:
            tui.display_invalid_choice()


def export_data_menu(data: List[Dict[str, Any]]) -> None:
    """Handle Export Data menu."""
    while True:
        choice = tui.export_data_submenu()
        
        if choice.upper() == tui.EXPORT_TXT:
            visual.export_to_txt(data)
        
        elif choice.upper() == tui.EXPORT_CSV:
            visual.export_to_csv(data)
        
        elif choice.upper() == tui.EXPORT_JSON:
            visual.export_to_json(data)
        
        elif choice.upper() == tui.MENU_EXIT:
            break
        
        else:
            tui.display_invalid_choice()


if __name__ == "__main__":
    main()



