from pyscript import document, display

heading = "student grade calculator :〃➜"
display(heading, target="heading")

def general_weighted_average(e):
    fname = document.getElementById("fname").value
    lname = document.getElementById("lname").value

    science = float(document.getElementById("sci").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("eng").value)
    filipino = float(document.getElementById("filo").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)

    units_subjects = (5, 3, 2, 1)
    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units
    subjects = ['science', 'math', 'english', 'filipino', 'ict', 'pe']

    summary = f"""{subjects[0]}: {science:.0f}
    {subjects[1]}: {math:.0f}
    {subjects[2]}: {english:.0f}
    {subjects[3]}: {filipino:.0f}
    {subjects[4]}: {ict:.0f}
    {subjects[5]}: {pe:.0f}
    """
    display(f"{fname} {lname}", target="student info")
    display(summary, target="summary")
    display(f'your general weighted average is {gwa:.2f}', target="output")

