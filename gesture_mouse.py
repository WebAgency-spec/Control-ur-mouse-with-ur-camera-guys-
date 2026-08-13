import cv2
import customtkinter as ctk
from PIL import Image,ImageTk
from camera import HandCamera
from gestures import detect_gesture
from mouse_control import move_cursor,click,scroll

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class GestureMouse(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Gesture Mouse")
        self.geometry("1100x700")
        self.minsize(900,600)

        self.camera=HandCamera()
        self.running=True
        self.pinching=False

        self.grid_columnconfigure(0,weight=3)
        self.grid_columnconfigure(1,weight=1)
        self.grid_rowconfigure(1,weight=1)

        self.title_label=ctk.CTkLabel(
            self,
            text="GESTURE MOUSE",
            font=ctk.CTkFont(size=28,weight="bold")
        )
        self.title_label.grid(
            row=0,
            column=0,
            columnspan=2,
            padx=25,
            pady=(20,10),
            sticky="w"
        )

        self.camera_frame=ctk.CTkFrame(self)
        self.camera_frame.grid(
            row=1,
            column=0,
            padx=(25,10),
            pady=15,
            sticky="nsew"
        )

        self.camera_frame.grid_rowconfigure(0,weight=1)
        self.camera_frame.grid_columnconfigure(0,weight=1)

        self.camera_label=ctk.CTkLabel(
            self.camera_frame,
            text="Starting camera..."
        )
        self.camera_label.grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        self.panel=ctk.CTkFrame(self)
        self.panel.grid(
            row=1,
            column=1,
            padx=(10,25),
            pady=15,
            sticky="nsew"
        )

        self.status_title=ctk.CTkLabel(
            self.panel,
            text="SYSTEM STATUS",
            font=ctk.CTkFont(size=16,weight="bold")
        )
        self.status_title.pack(
            padx=20,
            pady=(25,5)
        )

        self.status=ctk.CTkLabel(
            self.panel,
            text="● ACTIVE",
            text_color="#00ff88",
            font=ctk.CTkFont(size=20,weight="bold")
        )
        self.status.pack(pady=(0,25))

        self.gesture_title=ctk.CTkLabel(
            self.panel,
            text="CURRENT GESTURE",
            font=ctk.CTkFont(size=14,weight="bold")
        )
        self.gesture_title.pack(pady=(10,5))

        self.gesture_label=ctk.CTkLabel(
            self.panel,
            text="NONE",
            font=ctk.CTkFont(size=26,weight="bold")
        )
        self.gesture_label.pack(pady=(0,30))

        self.speed_title=ctk.CTkLabel(
            self.panel,
            text="CURSOR SPEED"
        )
        self.speed_title.pack(pady=(10,0))

        self.speed_value=ctk.CTkLabel(
            self.panel,
            text="0.70"
        )
        self.speed_value.pack()

        self.speed_slider=ctk.CTkSlider(
            self.panel,
            from_=0.1,
            to=2.0,
            number_of_steps=38,
            command=self.change_speed
        )
        self.speed_slider.set(0.7)
        self.speed_slider.pack(
            padx=25,
            pady=(5,25),
            fill="x"
        )

        self.scroll_title=ctk.CTkLabel(
            self.panel,
            text="SCROLL SPEED"
        )
        self.scroll_title.pack(pady=(5,0))

        self.scroll_value=ctk.CTkLabel(
            self.panel,
            text="1"
        )
        self.scroll_value.pack()

        self.scroll_slider=ctk.CTkSlider(
            self.panel,
            from_=1,
            to=5,
            number_of_steps=4,
            command=self.change_scroll
        )
        self.scroll_slider.set(1)
        self.scroll_slider.pack(
            padx=25,
            pady=(5,30),
            fill="x"
        )

        self.stop_button=ctk.CTkButton(
            self.panel,
            text="STOP SYSTEM",
            height=45,
            fg_color="#d90429",
            hover_color="#a60320",
            command=self.stop
        )
        self.stop_button.pack(
            padx=25,
            pady=20,
            fill="x"
        )

        self.protocol(
            "WM_DELETE_WINDOW",
            self.stop
        )

        self.update_camera()

    def change_speed(self,value):
        from mouse_control import set_speed
        value=float(value)
        set_speed(value)
        self.speed_value.configure(
            text=f"{value:.2f}"
        )

    def change_scroll(self,value):
        from mouse_control import set_scroll_speed
        value=int(round(float(value)))
        set_scroll_speed(value)
        self.scroll_value.configure(
            text=str(value)
        )

    def update_camera(self):
        if not self.running:
            return

        frame,hand=self.camera.read()

        if frame is None:
            self.stop()
            return

        gesture=detect_gesture(hand)

        if hand is not None:
            index=hand[8]

            if gesture=="POINT":
                move_cursor(
                    index.x,
                    index.y
                )

            if gesture=="PINCH":
                if not self.pinching:
                    click()
                    self.pinching=True
            else:
                self.pinching=False

            if gesture=="THUMBS_UP":
                scroll(1)

            if gesture=="THUMBS_DOWN":
                scroll(-1)

        else:
            self.pinching=False

        self.gesture_label.configure(
            text=gesture.replace("_"," ")
        )

        frame=cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        image=Image.fromarray(frame)

        width=self.camera_label.winfo_width()
        height=self.camera_label.winfo_height()

        if width>10 and height>10:
            image.thumbnail(
                (width-20,height-20)
            )

        photo=ImageTk.PhotoImage(image)

        self.camera_label.configure(
            image=photo,
            text=""
        )

        self.camera_label.image=photo

        self.after(
            10,
            self.update_camera
        )

    def stop(self):
        if not self.running:
            return

        self.running=False

        try:
            self.camera.release()
        except:
            pass

        self.destroy()

app=GestureMouse()
app.mainloop()