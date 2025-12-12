# # import pygame
# # import sys
# # import random

# # # Initialize Pygame
# # pygame.init()

# # # Screen setup
# # WIDTH, HEIGHT = 800, 600
# # screen = pygame.display.set_mode((WIDTH, HEIGHT))
# # pygame.display.set_caption("Fighter Shooting Game")

# # # Colors
# # WHITE = (255, 255, 255)
# # BLACK = (0, 0, 0)
# # RED = (220, 0, 0)
# # BLUE = (0, 100, 255)
# # YELLOW = (255, 255, 0)

# # # Clock
# # clock = pygame.time.Clock()
# # FPS = 60

# # # Fonts
# # font = pygame.font.SysFont("arial", 28)
# # big_font = pygame.font.SysFont("arial", 60)

# # # Player setup
# # player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 70, 50, 50)
# # player_speed = 6

# # # Bullets and enemies
# # bullet_speed = 8
# # enemy_speed = 3
# # bullets = []
# # enemies = []
# # score = 0
# # game_over = False

# # # Function to create enemies
# # def spawn_enemies(num=5):
# #     return [pygame.Rect(random.randint(0, WIDTH - 40), random.randint(-300, 0), 40, 40) for _ in range(num)]

# # enemies = spawn_enemies()

# # # Restart game
# # def reset_game():
# #     global bullets, enemies, score, game_over, player
# #     bullets = []
# #     enemies = spawn_enemies()
# #     score = 0
# #     game_over = False
# #     player.x = WIDTH // 2 - 25
# #     player.y = HEIGHT - 70

# # # Game loop
# # while True:
# #     screen.fill(BLACK)
# #     keys = pygame.key.get_pressed()

# #     for event in pygame.event.get():
# #         if event.type == pygame.QUIT:
# #             pygame.quit()
# #             sys.exit()

# #         if not game_over:
# #             if event.type == pygame.KEYDOWN:
# #                 if event.key == pygame.K_SPACE:
# #                     bullet = pygame.Rect(player.x + player.width // 2 - 5, player.y, 10, 20)
# #                     bullets.append(bullet)
# #         else:
# #             # Restart game on click
# #             if event.type == pygame.MOUSEBUTTONDOWN:
# #                 reset_game()

# #     if not game_over:
# #         # Move player
# #         if keys[pygame.K_LEFT] and player.x > 0:
# #             player.x -= player_speed
# #         if keys[pygame.K_RIGHT] and player.x < WIDTH - player.width:
# #             player.x += player_speed

# #         # Move bullets
# #         for bullet in bullets[:]:
# #             bullet.y -= bullet_speed
# #             if bullet.y < 0:
# #                 bullets.remove(bullet)

# #         # Move enemies
# #         for enemy in enemies[:]:
# #             enemy.y += enemy_speed
# #             if enemy.y > HEIGHT:
# #                 enemies.remove(enemy)
# #                 enemies.append(pygame.Rect(random.randint(0, WIDTH - 40), random.randint(-200, 0), 40, 40))

# #         # Bullet-enemy collision
# #         for bullet in bullets[:]:
# #             for enemy in enemies[:]:
# #                 if bullet.colliderect(enemy):
# #                     bullets.remove(bullet)
# #                     enemies.remove(enemy)
# #                     enemies.append(pygame.Rect(random.randint(0, WIDTH - 40), random.randint(-200, 0), 40, 40))
# #                     score += 10
# #                     break

# #         # Enemy-player collision
# #         for enemy in enemies:
# #             if player.colliderect(enemy):
# #                 game_over = True
# #                 break

# #         # Draw player, bullets, enemies
# #         pygame.draw.rect(screen, BLUE, player)
# #         for bullet in bullets:
# #             pygame.draw.rect(screen, YELLOW, bullet)
# #         for enemy in enemies:
# #             pygame.draw.rect(screen, RED, enemy)

# #         # Draw score
# #         score_text = font.render(f"Score: {score}", True, WHITE)
# #         screen.blit(score_text, (10, 10))

# #     else:
# #         # Game over screen
# #         over_text = big_font.render("GAME OVER", True, RED)
# #         restart_text = font.render("Click to Restart", True, WHITE)
# #         score_text = font.render(f"Your Score: {score}", True, YELLOW)

# #         screen.blit(over_text, (WIDTH // 2 - 160, HEIGHT // 2 - 100))
# #         screen.blit(score_text, (WIDTH // 2 - 90, HEIGHT // 2))
# #         screen.blit(restart_text, (WIDTH // 2 - 110, HEIGHT // 2 + 50))

# #     pygame.display.flip()
# #     clock.tick(FPS)




# from ursina import *
# from ursina.prefabs.first_person_controller import FirstPersonController

# app = Ursina()

# # Setup player (first-person controller)
# player = FirstPersonController()

# # Add a simple gun model attached to camera
# gun = Entity(model='cube', color=color.gray, parent=camera, position=(0.5, -0.5, 1), scale=(0.3, 0.3, 1))

# # Ground
# ground = Entity(model='plane', texture='white_cube', color=color.green, scale=(50, 1, 50), collider='box')

# # Enemies (red cubes)
# enemies = [Entity(model='cube', color=color.red, position=(i * 5, 0.5, 10 + i * 3), collider='box') for i in range(5)]

# def input(key):
#     if key == 'left mouse down':
#         # Shoot
#         bullet = Entity(model='cube', color=color.yellow, scale=(0.1, 0.1, 0.5),
#                         position=gun.world_position, rotation=gun.world_rotation)
#         bullet.animate_position(bullet.position + bullet.forward * 50, duration=0.5, curve=curve.linear)
#         destroy(bullet, delay=0.5)

#         # Simple hit detection
#         for enemy in enemies:
#             if distance(enemy.position, player.position) < 20:
#                 enemy.color = color.orange

# # Lighting and sky
# DirectionalLight().look_at(Vec3(1, -1, -1))
# Sky(color=color.rgb(135, 206, 235))

# app.run()


# ---------------------------------------
# STUDENT RECORD SYSTEM (FIXED VERSION)
# ---------------------------------------

# student_records = []   # This will store all student dictionaries


# def add_student():
#     print("\n--- Add Student Record ---")
#     roll = int(input("Enter roll number: "))
#     name = input("Enter student name: ")
#     grade = input("Enter grade: ")
#     marks = int(input("Enter total marks: "))

#     # Check duplicate roll
#     for s in student_records:
#         if s["roll"] == roll:
#             print("A student with this roll number already exists!")
#             return

#     student = {
#         "roll": roll,
#         "name": name,
#         "grade": grade,
#         "marks": marks
#     }

#     student_records.append(student)
#     print("Student added successfully!")


# def view_student():
#     print("\n--- View Student Records ---")
#     if not student_records:
#         print("No student records found.")
#         return

#     for s in student_records:
#         print(f"Roll: {s['roll']}, Name: {s['name']}, Grade: {s['grade']}, Marks: {s['marks']}")


# def search_student():
#     print("\n--- Search Student Record ---")
#     roll = int(input("Enter roll number to search: "))

#     for s in student_records:
#         if s["roll"] == roll:
#             print(f"Record found: Roll: {s['roll']}, Name: {s['name']}, Grade: {s['grade']}, Marks: {s['marks']}")
#             return

#     print("No student record found with this roll number.")


# def update_student():
#     print("\n--- Update Student Record ---")
#     roll = int(input("Enter roll number to update: "))

#     for s in student_records:
#         if s["roll"] == roll:
#             print("Leave field empty to keep the same value.")
            
#             new_name = input("Enter new name: ")
#             new_grade = input("Enter new grade: ")
#             new_marks = input("Enter new marks: ")

#             if new_name:
#                 s["name"] = new_name
#             if new_grade:
#                 s["grade"] = new_grade
#             if new_marks:
#                 s["marks"] = int(new_marks)

#             print("Student record updated!")
#             return

#     print("No student found with that roll number.")


# def delete_student():
#     print("\n--- Delete Student Record ---")
#     roll = int(input("Enter roll number to delete: "))

#     for s in student_records:
#         if s["roll"] == roll:
#             student_records.remove(s)
#             print("Student record deleted!")
#             return

#     print("No student found with this roll number.")


# # -------------------------
# # MAIN PROGRAM LOOP
# # -------------------------
# while True:
#     print("\n=====================================")
#     print("        SCHOOL STUDENT SYSTEM        ")
#     print("=====================================")
#     print("1. Add Student")
#     print("2. View All Students")
#     print("3. Search Student")
#     print("4. Update Student")
#     print("5. Delete Student")
#     print("6. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         add_student()
#     elif choice == "2":
#         view_student()
#     elif choice == "3":
#         search_student()
#     elif choice == "4":
#         update_student()
#     elif choice == "5":
#         delete_student()
#     elif choice == "6":
#         print("Exiting program... Goodbye!")
#         break
#     else:
#         print("Invalid choice! Please try again.")


# ---------------------------------------------------
# Koluthin Lyrics – Print Only (No Audio, No pydub)
# # ---------------------------------------------------
# LYRICS_LINES = [
#     "Un vaasam nuzhaikkuthadi",
#     "En kootta udaikkuthadi",
#     "En aasa vedikkuthadi",
#     "Un paasam yeriyuthadi",

#     "Un vaasam nuzhaikkuthadi",
#     "En kootta udaikkuthadi",
#     "En aasa vedikkuthadi",
#     "Un paasam yeriyuthadi",

#     "Pottuvacha en rathiname",
#     "Varanju vacha en sithirame",
#     "Poo mudichu nee pogaiyila",
#     "Thee pidichu naan saavurene",
#     "Thee pidichu naan saavurene",
#     "Thee pidichu naan saavurene"
# ]

# def assemble_song(lines):
#     print("\n--- KOLUTHIN LYRICS ---\n")
#     for line in lines:
#         print(line)
#     print("\n------------------------\n")

# if __name__ == "__main__":
#     assemble_song(LYRICS_LINES)





