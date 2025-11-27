
from pyscript import document
clubs = {
    "Basketball Varsity": {
        'Description':'Learn and improve your agility, strength, and teamwork',
        'Location':'OBMC Quadrangle',
        'Club Moderator':'Mr. Bjorn Amargo',
        'Number of Members': '30'
    },
    "Volleyball Varsity": {
        'Description':'Learn and improve your agility, strength, and teamwork',
        'Location':'OBMC Quadrangle',
        'Club Moderator':'Mr. Mark Gervacio',
        'Number of Members': '30'
    },

    "Dance Club": {
        'Description':'Be creative and show passion',
        'Location':'Gym Room',
        'Club Moderator':'Mr. Akihiro Marutani',
        'Number of Members': '13'
    },
    "Social Sciences Club": {
        'Description':'Learn history',
        'Location':'7th Floor',
        'Club Moderator':'Ms. Neena Libramonte',
        'Number of Members': '19'
}
}

def show_info(event=None):
    selected = document.querySelector("#club-select").value
    info = clubs.get(selected, {})
    lines = [f"Club Name: {selected}"]
    for key, value in info.items():
        lines.append(f"{key}: {value}")
    document.querySelector("#club-info").innerText = "\n".join(lines)
