# Alien Shooter: Survival Mode

This project is a dynamic 2D space shooter developed using Python and the Pygame library, designed to test the player's reflexes. Going beyond the classic "Space Invaders" logic, it introduces a more challenging "Survival" mechanic where aliens spawn at random locations, fall at varying speeds, and perform wobbling movements along the horizontal axis.

## 🚀 Features

* **Dynamic & Random Spawn System:** Aliens are generated at random X-coordinates just above the screen at specific time intervals using Pygame Timer Events.
* **Complex Enemy Movement:** Enemies don't just fall straight down; each alien is assigned a random vertical drop speed and a horizontal wobble speed, bouncing off the screen edges.
* **Smooth Ship Control:** The player can smoothly navigate the ship using the left and right arrow keys.
* **Strategic Shooting Mechanics:** The number of active bullets on the screen is strictly limited, requiring strategic timing (Fire with the Space key).
* **Pixel-Perfect Collision Detection:** Utilizes Pygame's `sprite.groupcollide` and `spritecollideany` methods for accurate bullet-alien and ship-alien collision calculations.

## 🛠️ Technologies Used

* **Language:** Python 3
* **Library:** Pygame (Sprite management, Event Timers, Collision Detection)

## 💻 Installation and Setup

Follow these steps to run the project locally:

1.  **Prerequisites:** Make sure Python 3.x and pip are installed.
2.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/](https://github.com/)[Your GitHub Username]/alien-shooter-survival.git
    ```
3.  **Navigate to the Directory:**
    ```bash
    cd alien-shooter-survival
    ```
4.  **Install Dependencies:**
    ```bash
    pip install pygame
    ```
5.  **Launch the Game:**
    ```bash
    python main.py
    ```

## 🎮 Controls

* **Left Arrow Key:** Move left.
* **Right Arrow Key:** Move right.
* **Spacebar:** Shoot.
* **Q Key:** Quit the game safely.

## 📷 Screenshots

![alt text](image.png)
