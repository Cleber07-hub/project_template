"""
This module is responsible for visualising the data using Matplotlib.
Any visualisations should be generated via functions in this module.
"""

import matplotlib.pyplot as plt
import process
from exporter import ExporterFactory
from typing import List, Dict, Any


def pie_chart_reviews_by_park(data: List[Dict[str, Any]]) -> None:
    """Display a pie chart of number of reviews per park."""
    counts = process.count_reviews_per_park(data)
    
    parks = list(counts.keys())
    values = list(counts.values())
    
    plt.figure(figsize=(10, 8))
    plt.pie(values, labels=parks, autopct='%1.1f%%', startangle=90)
    plt.title('Number of Reviews by Park')
    plt.tight_layout()
    plt.show()


def bar_chart_top_locations(data: List[Dict[str, Any]], park: str) -> None:
    """Display bar chart of top 10 locations by average rating for a park."""
    top_locations = process.get_top_locations_by_avg_rating(data, park, limit=10)
    
    if not top_locations:
        print(f"No reviews found for park: {park}\n")
        return
    
    locations = [loc[0] for loc in top_locations]
    ratings = [loc[1] for loc in top_locations]
    
    plt.figure(figsize=(12, 6))
    plt.bar(range(len(locations)), ratings, color='steelblue')
    plt.xlabel('Reviewer Location', fontsize=12)
    plt.ylabel('Average Rating', fontsize=12)
    plt.title(f'Top 10 Locations by Average Rating for {park}', fontsize=14)
    plt.xticks(range(len(locations)), locations, rotation=45, ha='right')
    plt.ylim(0, 5)
    plt.tight_layout()
    plt.show()


def bar_chart_monthly_ratings(data: List[Dict[str, Any]], park: str) -> None:
    """Display bar chart of average rating by month for a park."""
    monthly_data = process.get_monthly_average_ratings(data, park)
    
    if not monthly_data:
        print(f"No reviews found for park: {park}\n")
        return
    
    months = [m[0] for m in monthly_data]
    ratings = [m[1] for m in monthly_data]
    
    plt.figure(figsize=(12, 6))
    plt.bar(range(len(months)), ratings, color='steelblue')
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Average Rating', fontsize=12)
    plt.title(f'Average Rating by Month for {park}', fontsize=14)
    plt.xticks(range(len(months)), months, rotation=45, ha='right')
    plt.ylim(0, 5)
    plt.tight_layout()
    plt.show()


def export_to_txt(data: List[Dict[str, Any]]) -> None:
    """Export aggregate data to TXT file using OOP exporter."""
    export_data = process.get_export_data(data)
    exporter = ExporterFactory.create_exporter('TXT', data, export_data)
    if exporter.export():
        print(f"Data exported successfully to export_data.txt\n")


def export_to_csv(data: List[Dict[str, Any]]) -> None:
    """Export aggregate data to CSV file using OOP exporter."""
    export_data = process.get_export_data(data)
    exporter = ExporterFactory.create_exporter('CSV', data, export_data)
    if exporter.export():
        print(f"Data exported successfully to export_data.csv\n")


def export_to_json(data: List[Dict[str, Any]]) -> None:
    """Export aggregate data to JSON file using OOP exporter."""
    export_data = process.get_export_data(data)
    exporter = ExporterFactory.create_exporter('JSON', data, export_data)
    if exporter.export():
        print(f"Data exported successfully to export_data.json\n")


