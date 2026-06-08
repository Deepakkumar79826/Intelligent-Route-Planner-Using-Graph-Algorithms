"""
route_summary.py

Generate Route Summary Report
"""

from datetime import datetime


class RouteSummary:

    def __init__(
            self,
            source,
            destination,
            path,
            distance):

        self.source = source
        self.destination = destination
        self.path = path
        self.distance = distance

    def estimate_time(self):
        """
        Estimate travel time

        Assumption:
        Average speed = 40 km/hr
        """

        avg_speed = 40

        hours = self.distance / avg_speed

        minutes = round(hours * 60)

        return minutes

    def generate_summary(self):

        summary = f"""
=========================================
        ROUTE SUMMARY REPORT
=========================================

Generated On:
{datetime.now()}

Source:
{self.source}

Destination:
{self.destination}

Shortest Route:
{' -> '.join(self.path)}

Total Distance:
{self.distance} km

Estimated Time:
{self.estimate_time()} minutes

Total Stops:
{len(self.path)-1}

=========================================
"""

        return summary

    def display_summary(self):

        print(
            self.generate_summary()
        )