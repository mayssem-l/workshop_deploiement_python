from mcp.server.fastmcp import FastMCP
import os
import json

app = FastMCP(name="FlightsServer")
FLIGHTS_PATH = os.path.join(os.path.dirname(__file__), "flights.json")


def _load_flights():
    with open(FLIGHTS_PATH, "r", encoding="utf-8") as f:
        return json.load(f).get("flights", [])


@app.resource("flights://today")
def flights_resource():
    """Returns a list of today's flights."""
    with open(FLIGHTS_PATH, "r", encoding="utf-8") as f:
        return f.read()


@app.tool()
def find_flight(flight_number: str) -> str:
    """Finds a flight by its flight number (ex: AF1234)"""
    flights = _load_flights()
    for flight in flights:
        if flight.get("flight_number", "").upper() == flight_number.upper():
            return f"""✈️Vol {flight["flight_number"]} ({flight["airline"]})
                {flight["departure_city"]} → {flight["arrival_city"]}
                Départ : {flight["departure_time"]} | Arrivée :{flight["arrival_time"]}
                Statut : {flight["status"]}"""
    return f"Vol {flight_number} non trouvé aujourd'hui."

@app.tool()
def flights_to(destination: str) -> str:

    """Liste tous les vols à destination d'une ville aujourd'hui."""
    flights = _load_flights()
    matches = [f for f in flights if destination.lower() in f["arrival_city"].lower()]
    if not matches:
        return f"Aucun vol trouvé vers {destination.title()} aujourd'hui."
    result = f"Vols vers {destination.title()} ({len(matches)}trouvé(s)) :\n\n"
    for f in matches:
        result += f"• {f['flight_number']} ({f['airline']}) →{f['arrival_city']} à {f['arrival_time']} – {f['status']}\n"
    return result.strip()
"""une fonction pour trouver les vols avec un statut spécifique(ex: retardé, à l'heure)"""
@app.tool()
def flights_by_status(status: str) -> str:
    """Liste tous les vols avec un statut spécifique aujourd'hui."""
    flights = _load_flights()
    matches = [f for f in flights if status.lower() in f["status"].lower()]
    if not matches:
        return f"Aucun vol trouvé avec le statut '{status}' aujourd'hui."
    result = f"Vols avec le statut '{status}' ({len(matches)} trouvé(s)) :\n\n"
    for f in matches:
        result += f"• {f['flight_number']} ({f['airline']}) → {f['arrival_city']} à {f['arrival_time']} – {f['status']}\n"
    return result.strip()
"""une fonction me permettant de calculer la durée d'un vol avec son numéro de vol."""
@app.tool()
def flight_duration(flight_number: str) -> str:
    """Calcule la durée d'un vol en fonction de son numéro de vol."""
    flights = _load_flights()
    for flight in flights:
        if flight.get("flight_number", "").upper() == flight_number.upper():
            departure_time = flight["departure_time"]
            arrival_time = flight["arrival_time"]
            fmt = "%H:%M"
            from datetime import datetime
            tdelta = datetime.strptime(arrival_time, fmt) - datetime.strptime(departure_time, fmt)
            hours, remainder = divmod(tdelta.seconds, 3600)
            minutes = remainder // 60
            return f"La durée du vol {flight_number} est de {hours} heures et {minutes} minutes."
    return f"Vol {flight_number} non trouvé aujourd'hui."
if __name__ == "__main__":
    app.run(transport="stdio")
    

