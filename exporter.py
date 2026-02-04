"""
Exporter module containing object-oriented export classes.
Demonstrates OOP principles for exporting aggregate park data in multiple formats.
"""

import json
import csv
import os
from abc import ABC, abstractmethod
from typing import List, Dict, Any


class DataExporter(ABC):
    """Abstract base class for data exporters."""
    
    def __init__(self, data: List[Dict[str, Any]], export_data: List[Dict[str, Any]]):
        """
        Initialize the exporter.
        
        Args:
            data: The raw review data
            export_data: The aggregate export data for each park
        """
        self.data = data
        self.export_data = export_data
    
    @abstractmethod
    def export(self, filename: str) -> bool:
        """
        Export data to file.
        
        Args:
            filename: The output filename
            
        Returns:
            True if successful, False otherwise
        """
        pass
    
    @abstractmethod
    def get_format_name(self) -> str:
        """Get the name of the export format."""
        pass


class TXTExporter(DataExporter):
    """Exporter for TXT format."""
    
    def get_format_name(self) -> str:
        """Return the format name."""
        return "TXT"
    
    def export(self, filename: str = 'export_data.txt') -> bool:
        """
        Export aggregate data to TXT file.
        
        Args:
            filename: Output filename (default: export_data.txt)
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = os.path.join(os.path.dirname(__file__), filename)
            
            with open(filepath, 'w', encoding='utf-8') as file:
                file.write("=" * 100 + "\n")
                file.write("DISNEYLAND PARKS - AGGREGATE REVIEW DATA\n")
                file.write("=" * 100 + "\n\n")
                
                for park_info in self.export_data:
                    file.write(f"Park: {park_info['Park']}\n")
                    file.write(f"  Number of Reviews: {park_info['Number of Reviews']}\n")
                    file.write(f"  Positive Reviews: {park_info['Positive Reviews']}\n")
                    file.write(f"  Average Rating: {park_info['Average Rating']:.2f}\n")
                    file.write(f"  Countries: {park_info['Countries']}\n")
                    file.write("-" * 100 + "\n\n")
            
            return True
        
        except Exception as e:
            print(f"Error exporting to {self.get_format_name()}: {e}")
            return False


class CSVExporter(DataExporter):
    """Exporter for CSV format."""
    
    def get_format_name(self) -> str:
        """Return the format name."""
        return "CSV"
    
    def export(self, filename: str = 'export_data.csv') -> bool:
        """
        Export aggregate data to CSV file.
        
        Args:
            filename: Output filename (default: export_data.csv)
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = os.path.join(os.path.dirname(__file__), filename)
            
            with open(filepath, 'w', newline='', encoding='utf-8') as file:
                fieldnames = ['Park', 'Number of Reviews', 'Positive Reviews', 
                            'Average Rating', 'Countries']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                
                writer.writeheader()
                for park_info in self.export_data:
                    writer.writerow(park_info)
            
            return True
        
        except Exception as e:
            print(f"Error exporting to {self.get_format_name()}: {e}")
            return False


class JSONExporter(DataExporter):
    """Exporter for JSON format."""
    
    def get_format_name(self) -> str:
        """Return the format name."""
        return "JSON"
    
    def export(self, filename: str = 'export_data.json') -> bool:
        """
        Export aggregate data to JSON file.
        
        Args:
            filename: Output filename (default: export_data.json)
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = os.path.join(os.path.dirname(__file__), filename)
            
            with open(filepath, 'w', encoding='utf-8') as file:
                json.dump(self.export_data, file, indent=2)
            
            return True
        
        except Exception as e:
            print(f"Error exporting to {self.get_format_name()}: {e}")
            return False


class ExporterFactory:
    """Factory class for creating appropriate exporter instances."""
    
    @staticmethod
    def create_exporter(format_type: str, data: List[Dict[str, Any]], 
                       export_data: List[Dict[str, Any]]) -> DataExporter:
        """
        Create an exporter of the specified format.
        
        Args:
            format_type: The format type ('TXT', 'CSV', or 'JSON')
            data: The raw review data
            export_data: The aggregate export data
            
        Returns:
            An instance of the appropriate exporter class
            
        Raises:
            ValueError: If format_type is not recognized
        """
        format_type = format_type.upper()
        
        if format_type == 'TXT':
            return TXTExporter(data, export_data)
        elif format_type == 'CSV':
            return CSVExporter(data, export_data)
        elif format_type == 'JSON':
            return JSONExporter(data, export_data)
        else:
            raise ValueError(f"Unknown export format: {format_type}")
