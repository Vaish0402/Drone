# Skylark Drone AI Coordinator

## Overview
Skylark Drone AI is a web-based AI agent that manages drone operations, pilot assignments, and mission coordination. It handles:

- Pilot roster management
- Drone fleet management
- Assignment and conflict detection
- Urgent reassignments
- Conversational interface for interactive queries

The system integrates with **Google Sheets** for real-time 2-way synchronization (optional) or local CSV files for testing.

---

## Features

1. **Roster Management**
   - Query available pilots by location, skills, certifications
   - Update pilot status: Available / On Leave / Assigned
   - Calculates estimated mission cost

2. **Assignment Tracking**
   - Assign pilots and drones based on skills, location, availability, weather, and budget
   - Handle urgent reassignments
   - Tracks active assignments and mission status

3. **Drone Inventory**
   - Query by capabilities, availability, location
   - Track maintenance and weather compatibility

4. **Conflict Detection**
   - Detects overlapping assignments
   - Flags skill/certification mismatches
   - Budget overruns and weather risks

5. **Conversational Interface**
   - Chatbot UI (`chat.html`) to interact with Skylark Drone AI
   - Example commands:
     - `Assign mission PRJ002`
     - `Show available pilots Mumbai`
     - `Show available drones Bangalore`
     - `Status of PRJ001`
     - `Reassign mission PRJ002 urgently`

---


