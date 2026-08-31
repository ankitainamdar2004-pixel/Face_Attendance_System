from tkinter import *
from tkinter import messagebox

# Developer data
devs = [
    {
        "name": "Ankita Inamdar",
        "role": "Project Manager & Lead Developer",
        "email": "ankitainamdar235@gmail.com",
        "phone": "+91 8788022662"
    },

    {
        "name": "Ankita Inamdar",
        "role": "Backend Developer",
        "email": "ankitainamdar235@gmail.com",
        "phone": "+91 8788022662"
    },

    {
        "name": "Ankita Inamdar",
        "role": "Frontend Developer",
        "email": "ankitainamdar235@gmail.com",
        "phone": "+91 8788022662"
    },

    {
        "name": "Ankita Inamdar",
        "role": "UI/UX Designer",
        "email": "ankitainamdar235@gmail.com",
        "phone": "+91 8788022662"
    }
]


class DeveloperUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition Attendance System - Developers")
        self.root.geometry("1530x790+0+0")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f2f5")

        LEFT_W = 600
        RIGHT_W = 930

        # ===== LEFT PANEL =====
        left_frame = Frame(self.root, width=LEFT_W, height=790, bg="#1e40af")
        left_frame.place(x=0, y=0)

        Label(
            left_frame,
            text="Face Recognition\nAttendance System",
            font=("Helvetica", 26, "bold"),
            fg="white",
            bg="#1e40af",
            justify=CENTER
        ).place(relx=0.5, rely=0.35, anchor="center")

        Label(
            left_frame,
            text="Effortless Attendance Management",
            font=("Helvetica", 16),
            fg="#cbd5e1",
            bg="#1e40af"
        ).place(relx=0.5, rely=0.50, anchor="center")

        # ===== RIGHT PANEL =====
        right_frame = Frame(self.root, width=RIGHT_W, height=790, bg="#f0f2f5")
        right_frame.place(x=LEFT_W, y=0)

        Label(
            right_frame,
            text="Developer Team",
            font=("Segoe UI", 28, "bold"),
            bg="#f0f2f5",
            fg="#1e40af"
        ).place(x=40, y=40)

        # ===== Cards Frame =====
        cards_frame = Frame(right_frame, bg="#f0f2f5")
        cards_frame.place(x=40, y=120, width=RIGHT_W - 80, height=630)

        card_w = (RIGHT_W - 120) // 2
        card_h = 250

        idx = 0

        for r in range(2):
            for c in range(2):

                if idx >= len(devs):
                    break

                d = devs[idx]

                x = c * (card_w + 40)
                y = r * (card_h + 40)

                # Shadow
                shadow = Frame(cards_frame, bg="#cbd5e1")
                shadow.place(x=x + 4, y=y + 4, width=card_w, height=card_h)

                # Card
                card = Frame(cards_frame, bg="white", bd=0)
                card.place(x=x, y=y, width=card_w, height=card_h)

                # Top bar
                top_bar = Frame(card, bg="#1e40af", height=40)
                top_bar.pack(fill=X, side=TOP)

                Label(
                    top_bar,
                    text=d["name"],
                    font=("Segoe UI", 12, "bold"),
                    bg="#1e40af",
                    fg="white"
                ).pack(padx=10, pady=5, anchor=W)

                # Role
                Label(
                    card,
                    text=d["role"],
                    font=("Segoe UI", 11),
                    bg="white",
                    fg="#6b7280"
                ).place(x=20, y=70)

                # Function for popup
                def show_info(txt):
                    return lambda: messagebox.showinfo("Contact Info", txt)

                # Email Button
                Button(
                    card,
                    text="📧 " + d["email"],
                    font=("Segoe UI", 10),
                    bg="white",
                    fg="#1e40af",
                    bd=0,
                    cursor="hand2",
                    anchor="w",
                    command=show_info(d["email"])
                ).place(x=20, y=120, width=card_w - 40)

                # Phone Button
                Button(
                    card,
                    text="📞 " + d["phone"],
                    font=("Segoe UI", 10),
                    bg="white",
                    fg="#1e40af",
                    bd=0,
                    cursor="hand2",
                    anchor="w",
                    command=show_info(d["phone"])
                ).place(x=20, y=160, width=card_w - 40)

                idx += 1


# ===== MAIN =====
if __name__ == "__main__":
    root = Tk()
    app = DeveloperUI(root)
    root.mainloop()