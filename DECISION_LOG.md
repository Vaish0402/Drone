# Skylark Drone Management System - Project Specifications

## 1. Key Assumptions
* **Pilot Availability:** Only pilots with status **"Available"** and an `available_date` $\le$ `mission_start` are considered. 
* **One Pilot Per Mission:** Overlapping assignments are flagged as conflicts.
* **Drone Availability:** Drones with **"Available"** status and no current assignment are eligible. 
* **Exclusions:** Drones in maintenance or already assigned are excluded.
* **Weather Handling:** "Rainy" missions require drones rated **"IP43"** or **"Rain"** resistant; clear weather allows any drone.
* **Budget Constraints:** Calculated as $\text{Pilot Cost} = \text{daily\_rate} \times \text{mission\_duration}$. 
* **Warnings:** Exceeding the total budget triggers a system warning.
* **Urgent Reassignment:** Activated via the command *"Reassign mission [ID] urgently"*, forcing assignment to the next eligible pilot if needed.

---

## 2. Trade-offs and Design Decisions

| Area | Decision | Reason / Trade-off |
| :--- | :--- | :--- |
| **Data Source** | CSVs + optional Google Sheets 2-way sync | CSVs for local testing; Sheets for real-time updates. |
| **Assignment Logic** | Select lowest cost eligible pilot; drone matching location & weather | Simple, fast decision-making; may skip more experienced pilots. |
| **Conflict Detection** | Checks for overlapping assignments and skill/cert mismatches | Ensures mission feasibility; does not predict future conflicts. |
| **Interface** | Browser chatbot via `chat.html` + FastAPI `/chat` | User-friendly and interactive; limited NLP understanding. |
| **Error Handling** | JSON responses with clear messages | Improves UX; does not implement retries yet. |

---

## 3. Future Improvements
* **Multi-objective optimization** for selection based on skills, cost, and experience.
* **LLM Integration** for advanced natural language understanding in the chatbot.
* **Conflict Prediction** to prevent future assignment issues before they occur.
* **Enhanced UI** featuring mission timelines, advanced filters, and visual alerts.
* **Persistent Database** (e.g., PostgreSQL) to support multi-user real-time operations.

---

## 4. Urgent Reassignment Interpretation
The system treats urgent requests as a **forced mission assignment**:
1. **Replace** current pilot if necessary.
2. **Assign** the next best eligible pilot and compatible drone immediately.
3. **Update** pilot/drone status in the data source instantly.
4. **Trigger** a notification via the chat interface.

**Justification:** This logic simulates real-world emergency reassignments where mission deadlines or high-priority risks require immediate action over standard scheduling.