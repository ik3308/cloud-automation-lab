
import time

TOTAL_INSTANCES = 20
REPEAT_COUNT = 5

instances = {
    f"Guest_{i+1}": "IDLE"
    for i in range(TOTAL_INSTANCES)
}

for cycle in range(1, REPEAT_COUNT + 1):
    print(f"\n===== CYCLE {cycle} =====")

    for name in instances:
        instances[name] = "STARTED"
        print(name, "STARTED")

    time.sleep(2)

    for name in instances:
        instances[name] = "BACK"
        print(name, "BACK")

    time.sleep(1)

print("\nAll simulation tasks completed!")
