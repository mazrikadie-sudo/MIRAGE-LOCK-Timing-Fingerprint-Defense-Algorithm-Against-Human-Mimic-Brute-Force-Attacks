import math, time, random

# STORAGE
sessions = {}

#COLLECT RHYTHM
def record(session_id, delay):
    sessions.setdefault(session_id, []).append(delay)

#  ANALYSIS
def analyze(session_id):
    d = sessions.get(session_id, [])
    if len(d) < 10:
        return 1.0  # assume human initially

    mu = sum(d) / len(d)
    var = sum((x - mu) ** 2 for x in d) / len(d)
    sigma = math.sqrt(var)

    repeatability = 1 / (1 + abs(mu - d[-1]))
    entropy = sum(abs(d[i] - d[i-1]) for i in range(1, len(d))) / len(d)

    human_score = (1 / (sigma + 0.001)) * repeatability * (1 - entropy)
    return human_score

#DEFENSE 
def decision(score):
    if score < 0.25:
        return "BLOCK"
    elif score < 0.45:
        return "CAPTCHA"
    return "ALLOW"

#  SIMULATION 
def main():
    print("MIRAGE-LOCK ACTIVE")
    session = "session_001"

    for i in range(25):
        delay = random.uniform(0.05, 0.4)   # typing delay
        time.sleep(delay)
        record(session, delay)

        score = analyze(session)
        print(f"Attempt {i:02d} | HumanScore: {round(score,3)} => {decision(score)}")

if __name__ == "__main__":
    main()
