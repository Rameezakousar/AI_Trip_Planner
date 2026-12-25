
import os
from google import genai


def generate_trip(destination, start_date, end_date, budget, travelers, hotel, transport):

    prompt = f"""
You are an expert travel planner.

Create a professional travel itinerary.

Destination: {destination}
Start Date: {start_date}
End Date: {end_date}
Budget: ₹{budget}
Travelers: {travelers}
Hotel: {hotel}
Transport: {transport}

Rules:
- No introduction.
- No paragraphs.
- Use headings.
- Use bullet points.
- Create day-wise itinerary.
- Mention food.
- Mention attractions.
- Mention travel tips.
"""

    try:
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing.")

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        return response.text

    except Exception as e:
        print("Gemini Error:", e)

        return f"""
TRIP SUMMARY

Destination: {destination}
Dates: {start_date} to {end_date}
Travelers: {travelers}
Budget: ₹{budget}
Hotel: {hotel}
Transport: {transport}

DAY 1
- Check into hotel
- Visit famous attractions
- Enjoy local food

DAY 2
- Visit museums
- Explore local attractions
- Enjoy shopping

TRAVEL TIPS
- Carry water
- Start early
- Keep your belongings safe
"""
