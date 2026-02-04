"""
This module is responsible for processing the data.  It will largely contain functions that will recieve the overall dataset and 
perfrom necessary processes in order to provide the desired result in the desired format.
It is likely that most sections will require functions to be placed in this module.
"""

import csv
import os
from collections import defaultdict
from typing import List, Dict, Any, Optional, Tuple


def load_data() -> Optional[List[Dict[str, Any]]]:
    """Load data from the CSV file with robust path detection."""
    # Try multiple possible paths
    possible_paths = [
        'disneyland_reviews.csv',  # Root directory
        os.path.join('data', 'disneyland_reviews.csv'),  # Data subdirectory
    ]
    
    csv_path = None
    for path in possible_paths:
        if os.path.exists(path):
            csv_path = path
            break
    
    if csv_path is None:
        print(f"Error: CSV file not found. Tried: {possible_paths}")
        return None
    
    data = []
    try:
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
        
        print(f"Data loaded successfully!")
        print(f"Total number of reviews in dataset: {len(data)}\n")
        return data
    
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return None


def get_reviews_by_park(data: List[Dict[str, Any]], park: str) -> List[Dict[str, Any]]:
    """Get all reviews for a specific park (case-insensitive)."""
    reviews = [row for row in data if row.get('Branch', '').lower() == park.lower()]
    return reviews


def count_reviews_by_park_and_location(data: List[Dict[str, Any]], park: str, 
                                       location: str) -> int:
    """Count reviews for a specific park and reviewer location (case-insensitive)."""
    count = sum(1 for row in data 
                if row.get('Branch', '').lower() == park.lower() 
                and row.get('Reviewer_Location', '').lower() == location.lower())
    return count


def get_average_rating_by_park_year(data: List[Dict[str, Any]], park: str, 
                                     year: str) -> Optional[float]:
    """Get average rating for a park in a specific year (case-insensitive)."""
    ratings = []
    for row in data:
        if row.get('Branch', '').lower() == park.lower():
            year_month = row.get('Year_Month', '')
            if year_month.startswith(year):
                try:
                    rating = float(row.get('Rating', 0))
                    ratings.append(rating)
                except ValueError:
                    pass
    
    if not ratings:
        return None
    
    return sum(ratings) / len(ratings)


def get_average_score_by_park_location(data: List[Dict[str, Any]]) -> Dict[str, Dict[str, float]]:
    """Get average score for each park by reviewer location (case-insensitive)."""
    results = defaultdict(lambda: defaultdict(list))
    
    for row in data:
        park = row.get('Branch', '').lower()
        location = row.get('Reviewer_Location', '').lower()
        try:
            rating = float(row.get('Rating', 0))
            results[park][location].append(rating)
        except ValueError:
            pass
    
    # Calculate averages
    final_results = {}
    for park, locations in results.items():
        final_results[park] = {}
        for location, ratings in locations.items():
            final_results[park][location] = sum(ratings) / len(ratings)
    
    return final_results


def get_all_parks(data: List[Dict[str, Any]]) -> List[str]:
    """Get all unique parks in the dataset (preserving original case)."""
    parks = set()
    for row in data:
        park = row.get('Branch', '').strip()
        if park:
            parks.add(park)
    return sorted(list(parks))


def count_reviews_per_park(data: List[Dict[str, Any]]) -> Dict[str, int]:
    """Count number of reviews per park."""
    counts = defaultdict(int)
    for row in data:
        park = row.get('Branch', '').strip()
        if park:
            counts[park] += 1
    return dict(counts)


def get_top_locations_by_avg_rating(data: List[Dict[str, Any]], park: str, 
                                     limit: int = 10) -> List[Tuple[str, float]]:
    """Get top N locations with highest average rating for a park (case-insensitive)."""
    location_ratings = defaultdict(list)
    
    for row in data:
        if row.get('Branch', '').lower() == park.lower():
            location = row.get('Reviewer_Location', '').strip()
            try:
                rating = float(row.get('Rating', 0))
                location_ratings[location].append(rating)
            except ValueError:
                pass
    
    # Calculate averages and sort
    location_avgs = {}
    for location, ratings in location_ratings.items():
        location_avgs[location] = sum(ratings) / len(ratings)
    
    sorted_locations = sorted(location_avgs.items(), key=lambda x: x[1], reverse=True)
    return sorted_locations[:limit]


def get_monthly_average_ratings(data: List[Dict[str, Any]], park: str) -> List[Tuple[str, float]]:
    """Get average ratings by month for a park (case-insensitive)."""
    month_ratings = defaultdict(list)
    
    # Month mapping
    months = {
        '01': 'January', '02': 'February', '03': 'March', '04': 'April',
        '05': 'May', '06': 'June', '07': 'July', '08': 'August',
        '09': 'September', '10': 'October', '11': 'November', '12': 'December'
    }
    
    for row in data:
        if row.get('Branch', '').lower() == park.lower():
            year_month = row.get('Year_Month', '')
            # Handle different formats: YYYY-MM or YYYY-M
            if '-' in year_month:
                parts = year_month.split('-')
                if len(parts) >= 2:
                    month = parts[1].zfill(2)  # Pad with zero if needed
                    if month in months:
                        try:
                            rating = float(row.get('Rating', 0))
                            month_ratings[month].append(rating)
                        except ValueError:
                            pass
    
    # Calculate averages
    result = []
    for month_num in sorted(month_ratings.keys()):
        avg = sum(month_ratings[month_num]) / len(month_ratings[month_num])
        month_name = months.get(month_num, f"Month {month_num}")
        result.append((month_name, avg))
    
    return result


def get_export_data(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Get aggregate data for export."""
    parks = get_all_parks(data)
    export_data = []
    
    for park in parks:
        park_data = get_reviews_by_park(data, park)
        
        # Count reviews
        num_reviews = len(park_data)
        
        # Count positive reviews (rating >= 4)
        num_positive = sum(1 for row in park_data 
                          if float(row.get('Rating', 0)) >= 4)
        
        # Calculate average score
        ratings = []
        for row in park_data:
            try:
                ratings.append(float(row.get('Rating', 0)))
            except ValueError:
                pass
        avg_score = sum(ratings) / len(ratings) if ratings else 0
        
        # Count unique countries
        countries = set()
        for row in park_data:
            location = row.get('Reviewer_Location', '').strip()
            if location:
                countries.add(location)
        num_countries = len(countries)
        
        export_data.append({
            'Park': park,
            'Number of Reviews': num_reviews,
            'Positive Reviews': num_positive,
            'Average Rating': avg_score,
            'Countries': num_countries
        })
    
    return export_data



