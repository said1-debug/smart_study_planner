
# List to store all study sessions
sessions = []


def load_sessions():
    global sessions

    try:
        file = open("study_log.txt", "r")
        sessions = []

        for line in file:
            parts = line.strip().split(" ")
            if len(parts) == 4:
                subject, topic, date, duration = parts
                duration = int(duration)

                session = {
                    "subject": subject,
                    "topic": topic,
                    "date": date,
                    "duration": duration
                }
                sessions.append(session)

        file.close()
        print("Previous sessions loaded")

    except FileNotFoundError:
        print("No previous file found Starting fresh")
    except:
        print("Error loading file")


def save_sessions():
    #Save sessions to file when exiting
    try:
        file = open("study_log.txt", "w")

        for session in sessions:
            line = f"{session['subject']} {session['topic']} {session['date']} {session['duration']}\n"
            file.write(line)

        file.close()
        print("Sessions saved successfully")

    except:
        print("Error saving file:", e)


def classify_session(duration):
   #Classify session as Short Medium or long
    if duration < 30:
        return "Short"
    elif duration <= 90:
        return "Medium"
    else:
        return "Long"


def add_session():

    print("\nAdd New Session")

    subject = input("Enter subject name:")
    topic = input("Enter topic covered:")
    date = input("Enter date (like Monday or 15/08/2026)")

    # Get valid duration
    while True:
        try:
            duration = int(input("Enter duration in minutes "))
            if duration > 0:
                break
            else:
                print("Duration must be positive")
        except:
            print("Please enter  number")

    # Create and store
    session = {
        "subject": subject,
        "topic": topic,
        "date": date,
        "duration": duration
    }
    sessions.append(session)

    classification = classify_session(duration)
    print(f"\nSession added Classified as {classification}")


def view_sessions():
    print("\n" + "....................................." )
    print("ALL STUDY SESSIONS")
    print( "...................................." )

    if len(sessions) == 0:
        print(" No sessions logged yet")
        return


    print("  No   Subject       Topic         Duration    Type")

    count = 1
    for session in sessions:
        subject = session['subject']
        topic = session['topic']
        duration = session['duration']
        classification = classify_session(duration)


        if len(topic) > 18:
            topic = topic[:15] + "  "

        # Make subject shorter if too long
        if len(subject) > 10:
            subject = subject[:7] + "  "

        # Print each row
        print(f"  {count:<3} {subject:<12} {topic:<18} {duration:<9} {classification}")
        count += 1

    print("....................................")
    print(f"  Total sessions: {len(sessions)}")



def search_by_subject():

    print("\n Search by Subject")

    search = input("Enter subject name ").lower()

    if len(sessions) == 0:
        print("No sessions logged yet")
        return

    found = []
    total = 0

    for session in sessions:
        if session['subject'].lower() == search:
            found.append(session)
            total += session['duration']

    if len(found) == 0:
        print(f"No sessions found for: {search}")
        return

    print(f"\nFound {len(found)} session(s) for '{search}':")
    print("....................................")

    print("  #  Topic              Duration    Type")
    print("....................................")

    count = 1
    for session in found:
        topic = session['topic']
        duration = session['duration']
        classification = classify_session(duration)

        if len(topic) > 18:
            topic = topic[:15] + " "

        print(f"  {count:<3} {topic:<18} {duration:<9} {classification}")
        count += 1

    print("-" * 60)
    print(f"  Total time: {total} minutes ({total / 60:.1f} hours)")
    print("====================================")


def study_statistics():

    print("\n")
    print("STUDY STATISTICS")


    if len(sessions) == 0:
        print("No sessions logged yet")
        print("===============================================")
        return

    # Total hours
    total_minutes = 0
    for session in sessions:
        total_minutes += session['duration']
    total_hours = total_minutes / 60

    # Hours per subject
    subject_times = {}
    for session in sessions:
        subject = session['subject']
        if subject in subject_times:
            subject_times[subject] += session['duration']
        else:
            subject_times[subject] = session['duration']

    #weakest subject
    weakest = min(subject_times, key=subject_times.get)
    weakest_time = subject_times[weakest]

    #longest sesion
    longest = sessions[0]
    for session in sessions:
        if session['duration'] > longest['duration']:
            longest = session

    print(f"\n  Total hours studied: {total_hours:.1f} hours ({total_minutes} minutes)")

    print("\n  Time per subject:")

    print("  Subject        Minutes    Hours")


    for subject, minutes in subject_times.items():
        hours = minutes / 60
        # Make subject shorter if too long
        if len(subject) > 14:
            subject = subject[:11]
        print(f"  {subject:<14} {minutes:<10} {hours:.1f}")



    print(f"\n  Weakest subject: {weakest} ({weakest_time} min: {weakest_time / 60:.1f} hours)")

    print(f"\nLongest session:")
    print(f" Subject: {longest['subject']}")
    print(f" Topic: {longest['topic']}")
    print(f" Duration: {longest['duration']} minutes")
    print(f" Type: {classify_session(longest['duration'])}")
    print("............................................")


def main():

    load_sessions()

    while True:

        print("SMART STUDY PLANNER")
        print( "......................................" )
        print("1. Add a study session")
        print("2. View all sessions")
        print("3. Search by subject")
        print("4. View statistics")
        print("5. Save and exit")


        choice = input("Enter choice 1-5 ")

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            search_by_subject()
        elif choice == "4":
            study_statistics()
        elif choice == "5":
            print("\nSaving and exiting")
            save_sessions()
            break
        else:
            print("Invalid choice Please enter 1-5")

        input("\nPress Enter to continue")


if __name__ == "__main__":
    main()