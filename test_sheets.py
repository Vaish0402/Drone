from app.data_loader import DataLoader

# Initialize loader with Google Sheets enabled
loader = DataLoader(use_sheets=True)

# Load data
pilots = loader.load_pilots()
drones = loader.load_drones()
missions = loader.load_missions()

# Print first few rows
print("Pilots:")
print(pilots.head())
print("\nDrones:")
print(drones.head())
print("\nMissions:")
print(missions.head())
