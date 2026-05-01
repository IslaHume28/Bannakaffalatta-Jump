#
#Organised, well-commented code




# AI GENERATED (70%) - Claude AI wrote:
#   Particle system, Debris class, all Enemy classes (SpikeBall,
#   HeavenlyHost, Roboform), Platform class, PowerUp class,
#   make_platform/make_coin generation, respawn_after_death,
#   trigger_emp, move() physics & collision, update_world(),
#   draw_background(), draw_player(), draw_coin(),
#   draw_level_up(), draw_settings(), draw_pause()
#
# we think around 30%
#
#       aiden
#     - screen size, FPS, clock setup
#     - The entire LEVELS list (all 10 levels with names,
#       subtitles, difficulty values, Titanic story setting)
#     - all colour constants (SPACE, WHITE, GREEN etc.)
#     - Font setup
#     - handle_settings_input() and handle_pause_input()
#     - The entire main game loop (while True block)
#
#       jacob
#     - All TUTORIAL_DATA text (Doctor Who lore, controls,
#       platform guide, enemy guide, power-up guide, win guide)
#     - draw_tutorial() function
#   - load_settings() and save_settings()


#       isla
#     - draw_hud() function
#     - draw_title() function
#     - draw_game_over() function
#     - draw_win() function
#
# ----------------------------------------------------------------


import pygame
import sys
import random
import math
import json
import os




pygame.init()
pygame.mixer.init()
jump_sound = pygame.mixer.Sound("mori_sound-fx-jump-506428.mp3")
jump_sound.set_volume(0.5)



# ---------------- screen ----------------
WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bannakaffalatta Run!")
clock = pygame.time.Clock()
FPS = 60




# ---------------- colors, Efficient use of variables, constants, loops ----------------
SPACE        = (10, 10, 25)
WHITE        = (255, 255, 255)
GREEN        = (80, 240, 140)
DARK_GREEN   = (40, 180, 100)
YELLOW       = (255, 220, 0)
GOLD         = (255, 200, 50)
RED          = (255, 70, 70)
BANNA_RED    = (210, 50, 50)
BANNA_DARK   = (150, 30, 30)
SPIKE_BLACK  = (30, 15, 15)
BRIGHT_RED   = (255, 120, 120)
GRAY         = (180, 180, 180)
LIGHT_GRAY   = (220, 220, 220)
DARK         = (20, 20, 20)
SUIT_BLACK   = (25, 25, 35)
SUIT_LAPEL   = (40, 40, 55)
SHIRT_WHITE  = (230, 230, 240)
CYBER_CYAN   = (0, 220, 255)
CYBER_DIM    = (0, 100, 140)
CYAN         = (0, 255, 255)
PURPLE       = (180, 80, 255)
BLUE         = (100, 150, 255)
ORANGE       = (255, 150, 50)
PINK         = (255, 100, 200)
DARK_PANEL   = (15, 15, 40)
GOLD_HOST    = (220, 180, 60)
ROBO_SILVER  = (160, 170, 185)
DEBRIS_BROWN = (120, 90, 60)




# ---------------- fonts ----------------
font       = pygame.font.SysFont("Arial", 24, bold=True)
big_font   = pygame.font.SysFont("Arial", 52, bold=True)
title_font = pygame.font.SysFont("Arial", 64, bold=True)
small_font = pygame.font.SysFont("Arial", 16)
med_font   = pygame.font.SysFont("Arial", 20, bold=True)




# =====================================================================
# levels - Aiden, Multiple levels with increasing difficulty
# =====================================================================
LEVELS = [
   {"name":"The Boiler Room",    "sub":"Deep in the engine decks...",
    "score_target":8,  "gravity":0.45,"jump_power":-15,"max_speed":7,
    "enemy_chance":0.04,"crumble_chance":0.0,"moving_chance":0.0,
    "icy_chance":0.0,"bouncy_chance":0.10,"host_chance":0.0,"debris_chance":0.0,
    "platform_gap":(60,90),"min_plat_w":90,"bg_tint":(40,20,60)},
   {"name":"The Cargo Hold",     "sub":"Crates everywhere...",
    "score_target":16, "gravity":0.47,"jump_power":-15,"max_speed":7,
    "enemy_chance":0.06,"crumble_chance":0.05,"moving_chance":0.05,
    "icy_chance":0.0,"bouncy_chance":0.10,"host_chance":0.0,"debris_chance":0.0,
    "platform_gap":(65,95),"min_plat_w":85,"bg_tint":(30,30,60)},
   {"name":"The Kitchen",        "sub":"Watch out for the staff!",
    "score_target":26, "gravity":0.49,"jump_power":-14,"max_speed":7,
    "enemy_chance":0.08,"crumble_chance":0.08,"moving_chance":0.10,
    "icy_chance":0.0,"bouncy_chance":0.12,"host_chance":0.0,"debris_chance":0.0,
    "platform_gap":(68,98),"min_plat_w":80,"bg_tint":(20,40,60)},
   {"name":"The Grand Staircase","sub":"Elegant but dangerous...",
    "score_target":38, "gravity":0.51,"jump_power":-14,"max_speed":8,
    "enemy_chance":0.10,"crumble_chance":0.10,"moving_chance":0.12,
    "icy_chance":0.0,"bouncy_chance":0.12,"host_chance":0.02,"debris_chance":0.005,
    "platform_gap":(70,100),"min_plat_w":75,"bg_tint":(20,20,60)},
   {"name":"The Ballroom",       "sub":"The Host awaits...",
    "score_target":52, "gravity":0.53,"jump_power":-14,"max_speed":8,
    "enemy_chance":0.12,"crumble_chance":0.12,"moving_chance":0.14,
    "icy_chance":0.03,"bouncy_chance":0.12,"host_chance":0.04,"debris_chance":0.008,
    "platform_gap":(72,102),"min_plat_w":72,"bg_tint":(40,10,50)},
   {"name":"The Promenade Deck", "sub":"Ice forming on the hull...",
    "score_target":68, "gravity":0.55,"jump_power":-14,"max_speed":8,
    "enemy_chance":0.14,"crumble_chance":0.14,"moving_chance":0.16,
    "icy_chance":0.08,"bouncy_chance":0.10,"host_chance":0.05,"debris_chance":0.01,
    "platform_gap":(74,104),"min_plat_w":70,"bg_tint":(10,30,60)},
   {"name":"The Bridge",         "sub":"Robots everywhere!",
    "score_target":86, "gravity":0.57,"jump_power":-13,"max_speed":8,
    "enemy_chance":0.16,"crumble_chance":0.16,"moving_chance":0.18,
    "icy_chance":0.10,"bouncy_chance":0.10,"host_chance":0.07,"debris_chance":0.015,
    "platform_gap":(76,106),"min_plat_w":67,"bg_tint":(50,10,40)},
   {"name":"The Upper Hull",     "sub":"The ship is breaking apart!",
    "score_target":106,"gravity":0.59,"jump_power":-13,"max_speed":9,
    "enemy_chance":0.18,"crumble_chance":0.20,"moving_chance":0.20,
    "icy_chance":0.12,"bouncy_chance":0.10,"host_chance":0.09,"debris_chance":0.02,
    "platform_gap":(78,108),"min_plat_w":65,"bg_tint":(60,10,30)},
   {"name":"The Lifeboats",      "sub":"Almost there — run!",
    "score_target":128,"gravity":0.61,"jump_power":-13,"max_speed":9,
    "enemy_chance":0.20,"crumble_chance":0.24,"moving_chance":0.22,
    "icy_chance":0.14,"bouncy_chance":0.08,"host_chance":0.12,"debris_chance":0.025,
    "platform_gap":(80,110),"min_plat_w":62,"bg_tint":(70,20,20)},
   {"name":"The Escape Pod Bay", "sub":"Freedom is one jump away!",
    "score_target":152,"gravity":0.63,"jump_power":-13,"max_speed":9,
    "enemy_chance":0.22,"crumble_chance":0.28,"moving_chance":0.25,
    "icy_chance":0.16,"bouncy_chance":0.08,"host_chance":0.15,"debris_chance":0.03,
    "platform_gap":(82,112),"min_plat_w":60,"bg_tint":(80,20,10)},
]
MAX_LEVEL = len(LEVELS)




# ---------------- settings - Jacob, Saving high scores ----------------
SAVE_FILE = "banna_save.json"


def load_settings():
   defaults = {"high_score":0,"best_level":1,"show_controls":True}
   if os.path.exists(SAVE_FILE):
       try:
           with open(SAVE_FILE) as f:
               defaults.update(json.load(f))
       except Exception:
           pass
   return defaults


def save_settings(s):
   try:
       with open(SAVE_FILE,"w") as f: json.dump(s,f)
   except Exception:
       pass


settings = load_settings()


def get_level(): return LEVELS[min(current_level-1, MAX_LEVEL-1)]
# keep get_preset as alias so existing code still works
def get_preset(): return get_level()




# ---------------- states ----------------
STATE_TITLE    = "title"
STATE_TUTORIAL = "tutorial"
STATE_SETTINGS = "settings"
STATE_PLAYING  = "playing"
STATE_PAUSED   = "paused"
STATE_GAMEOVER = "gameover"
STATE_WIN      = "win"
STATE_LEVEL_UP = "levelup"
game_state = STATE_TITLE
title_anim = 0




# ---------------- player ----------------
player = pygame.Rect(250, 600, 28, 42)
vel_y = 0; vel_x = 0
acceleration = 0.8; friction = 0.85
on_ground = False; facing_right = True
double_jump_available = False; has_double_jump = False
EMP_MAX_COOLDOWN = 300
emp_cooldown = 0; EMP_RADIUS = 120
MAX_LIVES = 3; lives = MAX_LIVES; death_anim_timer = 0
blink_timer = 0; cyber_pulse = 0




# ---------------- camera ----------------
camera_y = 0; camera_shake = 0




# ---------------- world ----------------
platforms = []; coins = []; power_ups = []; particles = []; enemies = []; debris = []
NORMAL=0; MOVING=1; CRUMBLING=2; BOUNCY=3; ICY=4
score=0; alive=True; win=False
combo=0; combo_timer=0
invincible_timer=0; speed_boost_timer=0; magnet_timer=0
last_safe_y=600; last_safe_x=250
current_level = 1


tutorial_page=0; TUTORIAL_PAGES=6
settings_option=0; SETTINGS_OPTIONS=["Back"]
pause_option=0; PAUSE_OPTIONS=["Resume","Restart Level","Quit to Title"]




# =====================================================================
# particles - Ai
# =====================================================================
class Particle:
   def __init__(self,x,y,color,vx=0,vy=0,size=3,lifetime=30,grav=0.1):
       self.x=x; self.y=y; self.color=color
       self.vx=vx+random.uniform(-1,1); self.vy=vy+random.uniform(-2,0)
       self.size=size; self.lifetime=lifetime; self.max_lt=lifetime; self.grav=grav
   def update(self):
       self.x+=self.vx; self.y+=self.vy; self.vy+=self.grav; self.lifetime-=1
       return self.lifetime>0
   def draw(self,surface,cam_y):
       a=self.lifetime/self.max_lt; s=max(1,int(self.size*a))
       pygame.draw.circle(surface,self.color,(int(self.x),int(self.y+cam_y)),s)


def spawn_particles(x,y,color,count=10,spd=2,grav=0.15):
   for _ in range(count):
       particles.append(Particle(x,y,color,
           random.uniform(-spd,spd),random.uniform(-spd*1.2,0),
           random.randint(2,5),random.randint(20,45),grav))




# ----------------------------


# debris - Ai
# ----------------------------


class Debris:
   def __init__(self,cam_y):
       self.x=random.randint(10,WIDTH-10); self.y=cam_y-random.randint(50,200)
       self.w=random.randint(12,35); self.h=random.randint(8,20)
       self.vy=random.uniform(1.5,3.5); self.vx=random.uniform(-0.5,0.5)
       self.angle=random.uniform(0,360); self.spin=random.uniform(-3,3)
       self.color=random.choice([DEBRIS_BROWN,(100,100,110),(80,60,50),(140,120,100)])
   def update(self):
       self.x+=self.vx; self.y+=self.vy; self.vy*=1.01; self.angle+=self.spin
   def draw(self,surface,cam_y):
       sy=self.y+cam_y
       if -50<sy<HEIGHT+50:
           surf=pygame.Surface((self.w,self.h),pygame.SRCALPHA)
           pygame.draw.rect(surf,self.color,(0,0,self.w,self.h),border_radius=3)
           pygame.draw.rect(surf,DARK,(0,0,self.w,self.h),1,border_radius=3)
           rot=pygame.transform.rotate(surf,self.angle)
           rr=rot.get_rect(center=(int(self.x),int(sy)))
           surface.blit(rot,rr.topleft)
   def get_rect(self):
       return pygame.Rect(self.x-self.w//2,self.y-self.h//2,self.w,self.h)




# ----------------------------


# enemies - Ai
# ----------------------------
class SpikeBall:
   KIND="spikeball"
   def __init__(self,platform_rect):
       self.rect=pygame.Rect(platform_rect.x+platform_rect.width//2-14,platform_rect.y-28,28,28)
       self.plat=platform_rect; self.dir=random.choice([-1,1])
       self.speed=random.uniform(1.2,2.0); self.frame=random.uniform(0,math.pi*2)
   def update(self,_=None):
       self.rect.x+=self.dir*self.speed; self.frame+=0.12
       if self.rect.left<self.plat.x: self.dir=1
       elif self.rect.right>self.plat.x+self.plat.width: self.dir=-1
   def draw(self,surface,cam_y):
       x,y=self.rect.x,self.rect.y+cam_y; cx,cy=x+14,y+14
       pygame.draw.circle(surface,(130,50,200),(cx,cy),14)
       pygame.draw.circle(surface,PURPLE,(cx,cy),12)
       for i in range(8):
           ang=math.radians(i*45+self.frame*57)
           pygame.draw.circle(surface,(220,100,255),(int(cx+math.cos(ang)*17),int(cy+math.sin(ang)*17)),4)
       eo=3 if self.dir>0 else -3
       pygame.draw.circle(surface,WHITE,(cx-4+eo,cy-2),4)
       pygame.draw.circle(surface,WHITE,(cx+4+eo,cy-2),4)
       pygame.draw.circle(surface,DARK,(cx-3+eo,cy-1),2)
       pygame.draw.circle(surface,DARK,(cx+5+eo,cy-1),2)




class HeavenlyHost:
   KIND="host"
   def __init__(self,cam_y):
       self.x=float(random.choice([50,WIDTH-50]))
       self.y=float(cam_y-random.randint(80,250))
       self.rect=pygame.Rect(int(self.x)-16,int(self.y)-20,32,40)
       self.dir=1 if self.x<WIDTH//2 else -1
       self.vy=0.55; self.vx=self.dir*0.7
       self.frame=random.uniform(0,math.pi*2)
       self.halo_timer=random.randint(70,130); self.projectiles=[]
   def update(self,_=None):
       self.frame+=0.06
       self.x+=self.vx+math.sin(self.frame)*0.5; self.y+=self.vy
       if self.x<35: self.vx=abs(self.vx)
       if self.x>WIDTH-35: self.vx=-abs(self.vx)
       self.rect.center=(int(self.x),int(self.y))
       self.halo_timer-=1
       if self.halo_timer<=0:
           self.halo_timer=random.randint(90,150)
           self.projectiles.append([self.x,self.y+20,self.vx*1.5,3.0])
       for p in self.projectiles: p[0]+=p[2]; p[1]+=p[3]
       self.projectiles=[p for p in self.projectiles if 0<=p[0]<=WIDTH and p[1]<99999]
   def draw(self,surface,cam_y):
       x,y=int(self.x),int(self.y+cam_y)
       for side in(-1,1):
           wx=x+side*22
           pygame.draw.ellipse(surface,(240,220,100),(wx-12,y-18,24,36))
           pygame.draw.ellipse(surface,GOLD,(wx-10,y-15,20,30))
       pygame.draw.ellipse(surface,GOLD_HOST,(x-13,y-18,26,40))
       pygame.draw.ellipse(surface,(200,160,50),(x-11,y-16,22,36))
       pygame.draw.circle(surface,GOLD_HOST,(x,y-20),12)
       pygame.draw.circle(surface,(230,200,80),(x,y-21),10)
       hy=y-36+int(math.sin(self.frame*2)*2)
       pygame.draw.circle(surface,YELLOW,(x,hy),10,3)
       pygame.draw.circle(surface,WHITE,(x,hy),10,1)
       pygame.draw.line(surface,DARK,(x-5,y-21),(x-1,y-21),2)
       pygame.draw.line(surface,DARK,(x+1,y-21),(x+5,y-21),2)
       for p in self.projectiles:
           py=int(p[1]+cam_y)
           if -20<py<HEIGHT+20:
               pygame.draw.circle(surface,YELLOW,(int(p[0]),py),7,2)
               pygame.draw.circle(surface,GOLD,(int(p[0]),py),5,1)
   def get_projectile_world_rects(self):
       return [pygame.Rect(int(p[0])-7,int(p[1])-7,14,14) for p in self.projectiles]


## Enemies with basic A
class Roboform:
   KIND="roboform"
   def __init__(self,platform_rect):
       self.rect=pygame.Rect(platform_rect.x+platform_rect.width//2-12,platform_rect.y-36,24,36)
       self.plat=platform_rect; self.dir=random.choice([-1,1])
       self.speed=random.uniform(1.8,2.8); self.frame=0; self.alert=False
   def update(self,player_x=None):
       if player_x is not None and abs(player_x-self.rect.centerx)<200:
           self.alert=True; self.dir=1 if player_x>self.rect.centerx else -1
       else: self.alert=False
       spd=self.speed*(1.5 if self.alert else 1.0)
       self.rect.x+=self.dir*spd; self.frame+=0.15
       if self.rect.left<self.plat.x: self.rect.left=self.plat.x; self.dir=1
       elif self.rect.right>self.plat.x+self.plat.width: self.rect.right=self.plat.x+self.plat.width; self.dir=-1
   def draw(self,surface,cam_y):
       x,y=self.rect.x,self.rect.y+cam_y
       ac=RED if self.alert else ROBO_SILVER
       lo=int(math.sin(self.frame)*4)
       pygame.draw.rect(surface,(120,130,145),(x+2,y+26,8,10))
       pygame.draw.rect(surface,(120,130,145),(x+14,y+26-lo,8,10))
       pygame.draw.rect(surface,(100,110,125),(x,y+12,24,16),border_radius=3)
       pygame.draw.rect(surface,ROBO_SILVER,(x+1,y+13,22,14),border_radius=3)
       sc=RED if self.alert else (50,50,60)
       pygame.draw.circle(surface,sc,(x+12,y+20),4)
       pygame.draw.circle(surface,WHITE,(x+12,y+20),2)
       pygame.draw.rect(surface,(110,120,135),(x+2,y,20,14),border_radius=4)
       pygame.draw.rect(surface,ROBO_SILVER,(x+3,y+1,18,12),border_radius=4)
       pygame.draw.circle(surface,ac,(x+7,y+7),3)
       pygame.draw.circle(surface,ac,(x+17,y+7),3)
       ay=y+14+int(math.sin(self.frame+1)*3)
       pygame.draw.rect(surface,ROBO_SILVER,(x-5,ay,7,3))
       pygame.draw.rect(surface,ROBO_SILVER,(x+22,ay,7,3))
       if self.alert:
           pygame.draw.circle(surface,RED,(x+12,y-6),4)
           pygame.draw.circle(surface,(255,150,150),(x+12,y-6),2)




# ----------------------------
# platform - Ai
# ----------------------------


class Platform:
   def __init__(self,x,y,w,ptype=NORMAL):
       self.rect=pygame.Rect(x,y,w,15); self.type=ptype
       self.original_x=x; self.move_timer=random.uniform(0,math.pi*2)
       self.move_range=random.randint(50,100); self.crumble_timer=0; self.active=True
   @property
   def x(self): return self.rect.x
   @property
   def y(self): return self.rect.y
   @property
   def width(self): return self.rect.width
   @property
   def height(self): return self.rect.height
   def update(self):
       if self.type==MOVING:
           self.move_timer+=0.03
           self.rect.x=self.original_x+math.sin(self.move_timer)*self.move_range
       if self.type==CRUMBLING and self.crumble_timer>0:
           self.crumble_timer-=1
           if self.crumble_timer<=0: self.active=False
   def draw(self,surface,cam_y):
       if not self.active: return
       x,y=self.rect.x,self.rect.y+cam_y; w,h=self.rect.width,self.rect.height
       if self.type==NORMAL:
           pygame.draw.rect(surface,DARK_GREEN,(x,y+3,w,h))
           pygame.draw.rect(surface,GREEN,(x,y,w,h-3))
           pygame.draw.rect(surface,(120,255,180),(x+2,y+2,w-4,3))
       elif self.type==MOVING:
           pygame.draw.rect(surface,(40,100,180),(x,y+3,w,h))
           pygame.draw.rect(surface,BLUE,(x,y,w,h-3))
           pygame.draw.rect(surface,CYAN,(x+2,y+2,w-4,3))
           for i in range(3):
               ax=x+10+i*20
               pygame.draw.polygon(surface,WHITE,[(ax,y+7),(ax+5,y+4),(ax+5,y+10)])
       elif self.type==CRUMBLING:
           shk=random.randint(-2,2) if self.crumble_timer>0 else 0
           a=1.0 if self.crumble_timer==0 else self.crumble_timer/45
           col=(int(180*a),int(100*a),int(80*a))
           pygame.draw.rect(surface,col,(x+shk,y+3,w,h))
           pygame.draw.rect(surface,ORANGE,(x+shk,y,w,h-3))
           pygame.draw.line(surface,DARK,(x+w//3,y),(x+w//3+5,y+h),2)
           pygame.draw.line(surface,DARK,(x+2*w//3,y),(x+2*w//3-5,y+h),2)
       elif self.type==BOUNCY:
           pygame.draw.rect(surface,(180,40,130),(x,y+5,w,h-2))
           pygame.draw.rect(surface,PINK,(x,y,w,8))
           for i in range(int(w//15)):
               cx=x+10+i*15
               pygame.draw.arc(surface,WHITE,(cx-5,y-3,10,10),0,math.pi,2)
       elif self.type==ICY:
           pygame.draw.rect(surface,(70,160,210),(x,y+3,w,h))
           pygame.draw.rect(surface,(170,220,255),(x,y,w,h-3))
           pygame.draw.rect(surface,WHITE,(x+2,y+2,w-4,3))
           for i in range(int(w//20)):
               cx=x+12+i*20
               pygame.draw.polygon(surface,(200,240,255),[(cx,y-5),(cx-3,y+3),(cx+3,y+3)])
   def colliderect(self,other):
       return self.rect.colliderect(other) and self.active




# ----------------------------
# power-up - Ai, Logical structure, Power-ups
# ----------------------------


class PowerUp:
   DOUBLE_JUMP=0; SHIELD=1; SPEED=2; MAGNET=3
   def __init__(self,x,y,ptype):
       self.rect=pygame.Rect(x,y,22,22); self.type=ptype; self.bob=random.uniform(0,math.pi*2)
   def update(self): self.bob+=0.1
   def draw(self,surface,cam_y):
       x=self.rect.x; y=self.rect.y+math.sin(self.bob)*5+cam_y; g=15+math.sin(self.bob*2)*3
       if self.type==self.DOUBLE_JUMP:
           pygame.draw.circle(surface,CYBER_DIM,(x+11,int(y+11)),int(g))
           pygame.draw.circle(surface,CYBER_CYAN,(x+11,int(y+11)),10)
           pygame.draw.polygon(surface,WHITE,[(x+5,y+11),(x+2,y+5),(x+9,y+8)])
           pygame.draw.polygon(surface,WHITE,[(x+17,y+11),(x+20,y+5),(x+13,y+8)])
       elif self.type==self.SHIELD:
           pygame.draw.circle(surface,(140,110,10),(x+11,int(y+11)),int(g))
           pygame.draw.circle(surface,GOLD,(x+11,int(y+11)),10)
           pygame.draw.polygon(surface,WHITE,[(x+11,y+3),(x+18,y+8),(x+11,y+18),(x+4,y+8)])
       elif self.type==self.SPEED:
           pygame.draw.circle(surface,(160,80,10),(x+11,int(y+11)),int(g))
           pygame.draw.circle(surface,ORANGE,(x+11,int(y+11)),10)
           pygame.draw.polygon(surface,WHITE,[(x+13,y+3),(x+7,y+11),(x+11,y+11),(x+9,y+18),(x+15,y+10),(x+11,y+10)])
       elif self.type==self.MAGNET:
           pygame.draw.circle(surface,(100,30,160),(x+11,int(y+11)),int(g))
           pygame.draw.circle(surface,PURPLE,(x+11,int(y+11)),10)
           pygame.draw.arc(surface,WHITE,(x+3,int(y+3),16,16),math.pi,0,3)
           pygame.draw.line(surface,RED,(x+3,int(y+11)),(x+3,int(y+16)),3)
           pygame.draw.line(surface,BLUE,(x+19,int(y+11)),(x+19,int(y+16)),3)




# ----------------------------
# generation - Ai
# ----------------------------
def make_platform(y, lv=None):
   if lv is None: lv = get_level()
   min_w = lv["min_plat_w"]
   w = random.randint(min_w, min_w+55)
   x = random.randint(30, WIDTH-w-30)
   ptype = NORMAL; roll = random.random()
   cc=lv["crumble_chance"]; mc=lv["moving_chance"]
   bc=lv["bouncy_chance"];  ic=lv["icy_chance"]
   if roll<cc: ptype=CRUMBLING
   elif roll<cc+mc: ptype=MOVING
   elif roll<cc+mc+bc: ptype=BOUNCY
   elif roll<cc+mc+bc+ic: ptype=ICY
   return Platform(x,y,w,ptype)


def make_coin(p):
   return pygame.Rect(p.x+p.width//2-7,p.y-25,14,14)




# ----------------------------
# reset - Ai
# ----------------------------


def reset(level=1):
   global player,vel_y,vel_x,camera_y,score,alive,win
   global platforms,coins,power_ups,particles,enemies,debris
   global combo,combo_timer,invincible_timer,speed_boost_timer,magnet_timer
   global has_double_jump,double_jump_available
   global lives,death_anim_timer,last_safe_y,last_safe_x,emp_cooldown,game_state
   global current_level


   if score>settings["high_score"]: settings["high_score"]=score; save_settings(settings)
   current_level = level
   lives=MAX_LIVES; score=0
   vel_y=vel_x=0; camera_y=0; alive=True; win=False
   combo=combo_timer=0; invincible_timer=speed_boost_timer=magnet_timer=emp_cooldown=0
   has_double_jump=double_jump_available=False; death_anim_timer=0
   platforms.clear(); coins.clear(); power_ups.clear()
   particles.clear(); enemies.clear(); debris.clear()


   lv = get_level()
   start=Platform(200,HEIGHT-60,140,NORMAL); platforms.append(start)
   player.x=start.x+start.width//2-player.width//2; player.y=start.y-player.height
   last_safe_x,last_safe_y=player.x,start.y
   for i in range(1,14):
       p=make_platform(start.y-i*95, lv); platforms.append(p)
       if random.random()<0.65: coins.append(make_coin(p))
       if i>=4 and p.type==NORMAL and p.width>70 and random.random()<lv["enemy_chance"]*2:
           if random.random()<0.6: enemies.append(SpikeBall(p.rect))
           else: enemies.append(Roboform(p.rect))
   game_state=STATE_PLAYING


def respawn_after_death():
   global vel_y,vel_x,alive,invincible_timer,death_anim_timer
   vel_y=vel_x=0; player.x=last_safe_x; player.y=last_safe_y-player.height-5
   alive=True; invincible_timer=120; death_anim_timer=0
   spawn_particles(player.centerx,player.centery,CYBER_CYAN,20,3)




# ----------------------------
# emp pulse - Ai
# ----------------------------


def trigger_emp():
   global emp_cooldown,score
   if emp_cooldown>0: return
   emp_cooldown=EMP_MAX_COOLDOWN
   cx,cy=player.centerx,player.centery
   for i in range(24):
       ang=math.radians(i*15)
       vx=math.cos(ang)*random.uniform(3,6); vy=math.sin(ang)*random.uniform(3,6)
       particles.append(Particle(cx,cy-camera_y,CYBER_CYAN,vx,vy,4,35,-0.1))
       particles.append(Particle(cx,cy-camera_y,WHITE,vx*0.5,vy*0.5,2,20,-0.05))
   for e in enemies[:]:
       dist=math.hypot(e.rect.centerx-cx,e.rect.centery-cy)
       if dist<EMP_RADIUS:
           spawn_particles(e.rect.centerx,e.rect.centery,CYBER_CYAN,15,4)
           enemies.remove(e); score+=3
   for d in debris[:]:
       if math.hypot(d.x-cx,d.y-cy)<EMP_RADIUS:
           spawn_particles(d.x,d.y,ORANGE,8,3); debris.remove(d)




# ----------------------------
# player movement - ai, Player interaction / controls, Advanced physic
# ----------------------------


def move():
   global vel_y,vel_x,on_ground,camera_y,score,alive,win
   global combo,combo_timer,invincible_timer,speed_boost_timer,magnet_timer
   global has_double_jump,double_jump_available,facing_right,camera_shake
   global last_safe_x,last_safe_y,lives,death_anim_timer,game_state
   global emp_cooldown,blink_timer,cyber_pulse,current_level


   keys=pygame.key.get_pressed(); preset=get_preset()
   blink_timer+=1; cyber_pulse=(cyber_pulse+0.08)%(math.pi*2)
   if emp_cooldown>0: emp_cooldown-=1


   if not alive:
       if death_anim_timer>0: death_anim_timer-=1
       else:
           lives-=1
           if lives<=0:
               if score>settings["high_score"]: settings["high_score"]=score; save_settings(settings)
               game_state=STATE_GAMEOVER
           else: respawn_after_death()
       return
   if win: return


   if combo_timer>0: combo_timer-=1
   else: combo=0
   if invincible_timer>0: invincible_timer-=1
   if speed_boost_timer>0: speed_boost_timer-=1
   if magnet_timer>0: magnet_timer-=1


   sm=1.5 if speed_boost_timer>0 else 1.0
   cur_max=preset["max_speed"]*sm

   if keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]:
       if on_ground:
           vel_y = preset["jump_power"]
           on_ground = False
           double_jump_available = has_double_jump
           spawn_particles(player.centerx, player.bottom - camera_y, WHITE, 8)
           jump_sound.play()  # 🔊 play jump sound

       elif double_jump_available:
           vel_y = preset["jump_power"] * 0.85
           double_jump_available = False
           spawn_particles(player.centerx, player.bottom - camera_y, CYBER_CYAN, 12)
           jump_sound.play()  # 🔊 play jump sound


   if keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]:
       if on_ground:
           vel_y=preset["jump_power"]; on_ground=False
           double_jump_available=has_double_jump
           spawn_particles(player.centerx,player.bottom-camera_y,WHITE,8)
       elif double_jump_available:
           vel_y=preset["jump_power"]*0.85; double_jump_available=False
           spawn_particles(player.centerx,player.bottom-camera_y,CYBER_CYAN,12)


   vel_y=min(vel_y+preset["gravity"],16)
   player.x+=int(vel_x); player.x=max(0,min(WIDTH-player.width,player.x))
   if player.x in(0,WIDTH-player.width): vel_x=0
   player.y+=int(vel_y); on_ground=False


   for p in platforms:
       if not p.active: continue
       p.update()
       if player.colliderect(p.rect):
           if vel_y>0 and player.bottom-vel_y<=p.y+8:
               player.bottom=p.y
               if p.type==BOUNCY:
                   vel_y=preset["jump_power"]*1.35; camera_shake=5
                   spawn_particles(player.centerx,player.bottom-camera_y,PINK,15)
               elif p.type==CRUMBLING:
                   if p.crumble_timer==0: p.crumble_timer=45
                   vel_y=0; on_ground=True
               elif p.type==ICY:
                   vel_x*=0.995; vel_y=0; on_ground=True
               else:
                   vel_y=0; on_ground=True
               if on_ground:
                   double_jump_available=has_double_jump
                   if p.type in(NORMAL,BOUNCY,MOVING,ICY):
                       last_safe_x=player.x; last_safe_y=p.y


   if magnet_timer>0:
       for c in coins:
           dx=(c.x+7)-player.centerx; dy=(c.y+7)-player.centery; d=math.hypot(dx,dy)
           if 0<d<130: c.x-=int(dx/d*4); c.y-=int(dy/d*4)


   for c in coins[:]:
       if player.colliderect(c):
           coins.remove(c); combo+=1; combo_timer=120
           score+=1+combo//3; spawn_particles(c.x+7,c.y+7,YELLOW,8)


   for pu in power_ups[:]:
       pu.update()
       if player.colliderect(pu.rect):
           power_ups.remove(pu)
           spawn_particles(pu.rect.centerx,pu.rect.centery-camera_y,CYBER_CYAN,15,3)
           if pu.type==PowerUp.DOUBLE_JUMP: has_double_jump=True; double_jump_available=True
           elif pu.type==PowerUp.SHIELD: invincible_timer=300
           elif pu.type==PowerUp.SPEED: speed_boost_timer=300
           elif pu.type==PowerUp.MAGNET: magnet_timer=300


   for e in enemies[:]:
       if isinstance(e,Roboform): e.update(player.centerx)
       else: e.update()
       hit=False
       if player.colliderect(e.rect):
           if invincible_timer>0:
               enemies.remove(e)
               spawn_particles(e.rect.centerx,e.rect.centery,CYBER_CYAN,20,4); score+=5; continue
           elif vel_y>0 and player.bottom<e.rect.centery+12:
               enemies.remove(e); vel_y=preset["jump_power"]*0.7
               spawn_particles(e.rect.centerx,e.rect.centery,PURPLE,20,4); score+=5; continue
           else: hit=True
       if isinstance(e,HeavenlyHost):
           for wr in e.get_projectile_world_rects():
               if player.colliderect(wr):
                   if invincible_timer>0: e.projectiles.clear(); score+=2
                   else: hit=True; break
       if hit:
           alive=False; camera_shake=15; death_anim_timer=40
           spawn_particles(player.centerx,player.centery,RED,30,5); return


   for d in debris[:]:
       d.update()
       if player.colliderect(d.get_rect()):
           if invincible_timer>0: debris.remove(d)
           else:
               alive=False; camera_shake=10; death_anim_timer=40
               spawn_particles(player.centerx,player.centery,DEBRIS_BROWN,20,4); return


   if player.y<HEIGHT//2:
       target=HEIGHT//2-player.y; camera_y+=(target-camera_y)*0.1
   if camera_shake>0: camera_shake-=1
   if player.y-camera_y>HEIGHT+100:
       alive=False; camera_shake=15; death_anim_timer=40
       spawn_particles(player.centerx,HEIGHT,RED,20,3)


   # Level complete (Win/Lose Condition)
   lv = get_level()
   if score>=lv["score_target"]:
       if current_level>=MAX_LEVEL:
           win=True; game_state=STATE_WIN
           if score>settings["high_score"]: settings["high_score"]=score; save_settings(settings)
       else:
           game_state=STATE_LEVEL_UP
           if current_level>settings.get("best_level",1):
               settings["best_level"]=current_level; save_settings(settings)




# ----------------------------
# world update - ai
# ----------------------------


def update_world():
   if not platforms: return
   highest=min(platforms,key=lambda p:p.y)
   lv = get_level()
   diff = min(1.0, camera_y/4000)
   while highest.y>camera_y-8000:
       new_y=highest.y-random.randint(*lv["platform_gap"])
       p=make_platform(new_y, lv); platforms.append(p)
       if random.random()<0.65: coins.append(make_coin(p))
       if random.random()<0.09: power_ups.append(PowerUp(p.x+p.width//2-11,p.y-48,random.randint(0,3)))
       ec = lv["enemy_chance"] * max(0.4, diff)
       if random.random()<ec and p.type==NORMAL and p.width>70:
           roll = random.random()
           if roll<0.5: enemies.append(SpikeBall(p.rect))
           elif roll<0.85: enemies.append(Roboform(p.rect))
       if lv["host_chance"]>0 and random.random()<lv["host_chance"]*max(0.3,diff):
           enemies.append(HeavenlyHost(camera_y))
       if lv["debris_chance"]>0 and random.random()<lv["debris_chance"]*max(0.3,diff):
           debris.append(Debris(camera_y))
       highest=p
   platforms[:]=[p for p in platforms if p.y-camera_y<HEIGHT+400]
   coins[:]=[c for c in coins if c.y-camera_y<HEIGHT+400]
   power_ups[:]=[pu for pu in power_ups if pu.rect.y-camera_y<HEIGHT+400]
   enemies[:]=[e for e in enemies if (e.y if isinstance(e,HeavenlyHost) else e.rect.y)-camera_y<HEIGHT+500]
   debris[:]=[d for d in debris if d.y-camera_y<HEIGHT+400]
   particles[:]=[p for p in particles if p.update()]




# ----------------------------
# backround - Ai
# ----------------------------


stars=[(random.randint(0,WIDTH),random.randint(0,HEIGHT),random.randint(1,3)) for _ in range(90)]
TITANIC_HULL=[(0,0),(320,0),(360,20),(370,40),(340,55),(100,60),(60,45),(20,45),(0,30)]


def draw_background():
   screen.fill(SPACE)
   lv=get_level(); tint=lv["bg_tint"]
   nebula_colors=[tint,(tint[0]//2,tint[1]//2,min(255,tint[2]+30)),(min(255,tint[0]+20),tint[1]//3,tint[2]//2)]
   for i,col in enumerate(nebula_colors):
       off=(camera_y*(0.1+i*0.05))%(HEIGHT*2)
       for j in range(3):
           nx=(100+i*150+j*200)%WIDTH; ny=(off+j*300)%HEIGHT
           pygame.draw.circle(screen,col,(nx,int(ny)),80+i*30)
   for sx,sy,sz in stars:
       ssy=(sy+camera_y*(0.2+sz*0.1))%HEIGHT; b=150+sz*35
       pygame.draw.circle(screen,(b,b,b),(sx,int(ssy)),sz)
   syo=int((camera_y*0.05)%800)-400
   hull=[(x+60,y+50+syo) for x,y in TITANIC_HULL]
   if -60<hull[0][1]<HEIGHT+60:
       pygame.draw.polygon(screen,(20,18,35),hull)
       for i in range(6):
           px=80+i*45; py=72+syo
           if 0<py<HEIGHT:
               pygame.draw.circle(screen,(40,38,65),(px,py),5)
               pygame.draw.circle(screen,(60,55,90),(px,py),3)




# ----------------------------
# draw bannakaffalatta - Ai, Multiple Game Elements
# ----------------------------


def draw_player(cam_y):
   px,py=player.x,player.y+cam_y
   if camera_shake>0: px+=random.randint(-2,2); py+=random.randint(-2,2)
   if not alive:
       t=death_anim_timer/40
       pygame.draw.ellipse(screen,(int(220*t),int(60*t),int(60*t)),(px,py,player.width,player.height))
       return
   if invincible_timer>0 and(invincible_timer//5)%2==0:
       pygame.draw.circle(screen,GOLD,(int(px+14),int(py+21)),32,3)
   if speed_boost_timer>0:
       for i in range(3):
           tx=px-vel_x*(i+1)*3
           pygame.draw.rect(screen,ORANGE,(tx,py+6,player.width,player.height-6),1)
   if magnet_timer>0:
       r=int(55+math.sin(magnet_timer*0.2)*8)
       pygame.draw.circle(screen,PURPLE,(int(px+14),int(py+21)),r,1)
   w,h=player.width,player.height
   tc=(20,20,30); lb=int(math.sin(abs(vel_x)*0.5+blink_timer*0.25)*2) if not on_ground else 0
   pygame.draw.rect(screen,tc,(px+2,py+h-14+lb,9,14-lb),border_radius=3)
   pygame.draw.rect(screen,tc,(px+17,py+h-14-lb,9,14+lb),border_radius=3)
   pygame.draw.rect(screen,(10,10,10),(px+1,py+h-4+lb,11,4),border_radius=2)
   pygame.draw.rect(screen,(10,10,10),(px+16,py+h-4-lb,11,4),border_radius=2)
   jt=py+14; jh=h-28
   pygame.draw.rect(screen,SUIT_BLACK,(px,jt,w,jh),border_radius=3)
   mx=px+w//2
   shirt_pts=[(mx-2,jt+2),(mx+2,jt+2),(mx+5,jt+jh-2),(mx-5,jt+jh-2)]
   pygame.draw.polygon(screen,SHIRT_WHITE,shirt_pts)
   pygame.draw.polygon(screen,SUIT_LAPEL,[(px,jt+2),(px+10,jt+2),(mx-2,jt+jh),(px,jt+jh)])
   pygame.draw.polygon(screen,SUIT_LAPEL,[(px+w,jt+2),(px+w-10,jt+2),(mx+2,jt+jh),(px+w,jt+jh)])
   by_=jt-3
   pygame.draw.polygon(screen,DARK,[(mx-5,by_+3),(mx,by_+1),(mx+5,by_+3),(mx,by_+5)])
   cb=int(120+math.sin(cyber_pulse)*80)
   cc_=(0,cb,min(255,cb+60))
   if has_double_jump: cc_=(0,min(255,cb+60),min(255,cb+60))
   pygame.draw.rect(screen,cc_,(mx-4,jt+3,8,8),border_radius=2)
   pygame.draw.line(screen,cc_,(mx-3,jt+7),(mx-7,jt+7),1)
   pygame.draw.line(screen,cc_,(mx+3,jt+7),(mx+7,jt+7),1)
   sw=int(math.sin(blink_timer*0.12+1)*3)
   pygame.draw.rect(screen,SUIT_BLACK,(px-5,jt+1,6,jh-2),border_radius=2)
   pygame.draw.rect(screen,BANNA_RED,(px-6,jt+jh-5+sw,7,6),border_radius=2)
   pygame.draw.rect(screen,SUIT_BLACK,(px+w-1,jt+1,6,jh-2),border_radius=2)
   pygame.draw.rect(screen,BANNA_RED,(px+w,jt+jh-5-sw,7,6),border_radius=2)
   hw,hh=26,22; hx=px+(w-hw)//2; hy=py-2
   pygame.draw.ellipse(screen,BANNA_DARK,(hx+1,hy+2,hw,hh))
   pygame.draw.ellipse(screen,BANNA_RED,(hx,hy,hw,hh))
   pygame.draw.ellipse(screen,(230,80,80),(hx+5,hy+3,8,5))
   spikes=[(hx+3,hy+4,3,4),(hx+9,hy+1,4,5),(hx+16,hy+2,3,4),(hx+21,hy+7,4,5),
            (hx+2,hy+11,3,4),(hx+19,hy+13,3,4),(hx+7,hy+16,3,3),(hx+15,hy+17,3,3),
            (hx+12,hy-1,3,5)]
   for(sx,sy_,sw_,sh_) in spikes:
       pygame.draw.ellipse(screen,SPIKE_BLACK,(sx,sy_,sw_,sh_))
       pygame.draw.ellipse(screen,(60,20,20),(sx+1,sy_+1,max(1,sw_-2),max(1,sh_-3)))
   ey=hy+10; ew,eh=7,6; exo=2 if facing_right else -2
   bh=eh if blink_timer%160<148 else 2
   pygame.draw.ellipse(screen,(220,225,235),(hx+4+exo,ey,ew,bh))
   pygame.draw.ellipse(screen,(220,225,235),(hx+15+exo,ey,ew,bh))
   if bh>2:
       pygame.draw.circle(screen,(50,50,70),(hx+7+exo,ey+3),2)
       pygame.draw.circle(screen,(50,50,70),(hx+18+exo,ey+3),2)
       pygame.draw.circle(screen,WHITE,(hx+6+exo,ey+2),1)
       pygame.draw.circle(screen,WHITE,(hx+17+exo,ey+2),1)
   my=hy+hh-5
   pygame.draw.line(screen,BANNA_DARK,(hx+8,my),(hx+18,my),2)
   pygame.draw.line(screen,BANNA_DARK,(hx+12,ey+5),(hx+12,my-1),1)
   if emp_cooldown==0:
       gw=int(180+math.sin(cyber_pulse*3)*75)
       pygame.draw.circle(screen,(0,gw,gw),(mx,jt+7),6,2)


def draw_coin(c,cam_y):
   x=c.x+7; y=c.y+7+cam_y
   pygame.draw.circle(screen,(100,80,0),(x,int(y)),12)
   pygame.draw.circle(screen,GOLD,(x,int(y)),8)
   pygame.draw.circle(screen,YELLOW,(x,int(y)),6)
   pygame.draw.circle(screen,(255,250,200),(x-2,int(y)-2),2)




# ----------------------------


# HUD - Isla
# ----------------------------


def draw_hud():
   lv=get_level(); target=lv["score_target"]
   pygame.draw.rect(screen,(0,0,0),(5,5,220,96),border_radius=10)
   pygame.draw.rect(screen,(50,50,90),(5,5,220,96),2,border_radius=10)
   screen.blit(font.render(f"Score: {score}/{target}",True,WHITE),(15,10))
   screen.blit(small_font.render(f"Lvl {current_level}: {lv['name']}",True,CYBER_CYAN),(15,36))
   screen.blit(small_font.render(f"Best: {settings['high_score']}",True,GRAY),(15,55))
   if emp_cooldown==0:
       screen.blit(small_font.render("[E] EMP READY!",True,CYBER_CYAN),(15,75))
   else:
       screen.blit(small_font.render(f"EMP {int(100*(1-emp_cooldown/EMP_MAX_COOLDOWN))}%",True,(80,120,140)),(15,75))
   for i in range(MAX_LIVES):
       col=BANNA_RED if i<lives else (60,25,25)
       cx_=WIDTH-20-i*22
       pygame.draw.circle(screen,col,(cx_,22),8)
       if i<lives: pygame.draw.circle(screen,BRIGHT_RED,(cx_-2,19),3)
   # Level dots
   for i in range(MAX_LEVEL):
       dx=WIDTH-10-i*12
       if i==current_level-1: col=CYBER_CYAN
       elif i<current_level-1: col=(60,120,60)
       else: col=(40,40,60)
       pygame.draw.circle(screen,col,(dx,40),4)
   if combo>1:
       ct=font.render(f"x{combo} COMBO!",True,YELLOW)
       screen.blit(ct,(WIDTH//2-ct.get_width()//2,85))
   iy=68
   pw_=[(CYBER_CYAN,"2x") if has_double_jump else None,
        (GOLD,f"{invincible_timer//60}s") if invincible_timer>0 else None,
        (ORANGE,f"{speed_boost_timer//60}s") if speed_boost_timer>0 else None,
        (PURPLE,f"{magnet_timer//60}s") if magnet_timer>0 else None]
   pw_=[x for x in pw_ if x]
   for i,(col,lbl) in enumerate(pw_):
       bx=WIDTH-105+i*28
       pygame.draw.circle(screen,col,(bx,iy),8)
       screen.blit(small_font.render(lbl,True,WHITE),(bx-8,iy+10))
   prog=min(1.0,score/target); bw=110
   pygame.draw.rect(screen,DARK,(WIDTH-bw-12,10,bw,14),border_radius=7)
   pygame.draw.rect(screen,GREEN,(WIDTH-bw-12,10,int(bw*prog),14),border_radius=7)
   screen.blit(small_font.render(f"{int(prog*100)}%",True,WHITE),(WIDTH-bw-12+bw//2-12,12))
   if settings.get("show_controls") and camera_y<150:
       hint=small_font.render("A/D move  SPACE jump  E=EMP  P=pause",True,(70,70,70))
       screen.blit(hint,(WIDTH//2-hint.get_width()//2,HEIGHT-28))




# ----------------------------
# level up screen - Ai, Appropriately labelled functions/variables/classes
# ----------------------------


def draw_level_up():
   lv=LEVELS[current_level-1]
   next_lv=LEVELS[current_level] if current_level<MAX_LEVEL else None
   ov=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); ov.fill((0,0,0,200)); screen.blit(ov,(0,0))
   gw=int(200+math.sin(title_anim*4)*55)
   ht=big_font.render("LEVEL COMPLETE!",True,(gw,gw,50))
   screen.blit(ht,(WIDTH//2-ht.get_width()//2,120))
   screen.blit(font.render(f"Level {current_level}: {lv['name']}",True,GREEN),(WIDTH//2-130,195))
   screen.blit(med_font.render(f"Score: {score}",True,WHITE),(WIDTH//2-50,232))
   if next_lv:
       pygame.draw.rect(screen,(20,30,60),(WIDTH//2-150,272,300,100),border_radius=12)
       pygame.draw.rect(screen,CYBER_CYAN,(WIDTH//2-150,272,300,100),2,border_radius=12)
       screen.blit(med_font.render("NEXT LEVEL:",True,CYBER_CYAN),(WIDTH//2-130,284))
       screen.blit(font.render(f"Level {current_level+1}: {next_lv['name']}",True,WHITE),(WIDTH//2-130,310))
       screen.blit(small_font.render(next_lv["sub"],True,GRAY),(WIDTH//2-130,342))
       screen.blit(small_font.render(f"Target: {next_lv['score_target']} coins",True,YELLOW),(WIDTH//2-130,362))
   pygame.draw.rect(screen,(30,70,30),(WIDTH//2-100,392,200,46),border_radius=10)
   pygame.draw.rect(screen,GREEN,(WIDTH//2-100,392,200,46),2,border_radius=10)
   screen.blit(font.render("[ENTER] Next Level",True,GREEN),(WIDTH//2-88,404))
   pygame.draw.rect(screen,(30,30,60),(WIDTH//2-100,449,200,46),border_radius=10)
   pygame.draw.rect(screen,CYAN,(WIDTH//2-100,449,200,46),2,border_radius=10)
   screen.blit(font.render("[R] Restart Level",True,CYAN),(WIDTH//2-80,461))
   pygame.draw.rect(screen,(50,20,20),(WIDTH//2-100,506,200,46),border_radius=10)
   pygame.draw.rect(screen,RED,(WIDTH//2-100,506,200,46),2,border_radius=10)
   screen.blit(font.render("[ESC] Title",True,RED),(WIDTH//2-48,518))




# ----------------------------
# title screen - Isla, Menus
# ----------------------------
def draw_title():
   screen.fill(SPACE)
   for sx,sy,sz in stars:
       ssy=(sy+title_anim*30*sz)%HEIGHT; b=150+sz*35
       pygame.draw.circle(screen,(b,b,b),(sx,int(ssy)),sz)
   glow=int(180+math.sin(title_anim*2)*75)
   shadow=title_font.render("BANNAKAFFALATTA",True,(30,30,60))
   screen.blit(shadow,(WIDTH//2-shadow.get_width()//2+3,28))
   ts_=title_font.render("BANNAKAFFALATTA",True,(glow,60,60))
   screen.blit(ts_,(WIDTH//2-ts_.get_width()//2,25))
   sub=big_font.render("R U N !",True,CYBER_CYAN)
   screen.blit(sub,(WIDTH//2-sub.get_width()//2,93))
   bx=WIDTH//2-14; by_=int(148+math.sin(title_anim*3)*6)
   pygame.draw.rect(screen,SUIT_BLACK,(bx,by_+14,28,14),border_radius=2)
   pygame.draw.rect(screen,SHIRT_WHITE,(bx+10,by_+14,8,14))
   pygame.draw.rect(screen,SUIT_BLACK,(bx-4,by_+15,6,10),border_radius=2)
   pygame.draw.rect(screen,SUIT_BLACK,(bx+26,by_+15,6,10),border_radius=2)
   pygame.draw.rect(screen,(20,20,30),(bx+4,by_+27,8,10),border_radius=2)
   pygame.draw.rect(screen,(20,20,30),(bx+16,by_+27,8,10),border_radius=2)
   pygame.draw.ellipse(screen,BANNA_DARK,(bx+2,by_-1,24,18))
   pygame.draw.ellipse(screen,BANNA_RED,(bx+1,by_-2,24,18))
   for(sx,sy_,sw_,sh_) in[(bx+3,by_-1,3,4),(bx+10,by_-4,4,5),(bx+18,by_-2,3,4),(bx+21,by_+5,3,4)]:
       pygame.draw.ellipse(screen,SPIKE_BLACK,(sx,int(sy_),sw_,sh_))
   pygame.draw.ellipse(screen,(220,225,235),(bx+5,by_+6,6,5))
   pygame.draw.ellipse(screen,(220,225,235),(bx+17,by_+6,6,5))
   cg=int(150+math.sin(title_anim*4)*80)
   pygame.draw.circle(screen,(0,cg,cg),(bx+14,int(by_+19)),4,2)
   quote=small_font.render('"I am a Cybermon. I can save you!" — Bannakaffalatta',True,(130,130,180))
   screen.blit(quote,(WIDTH//2-quote.get_width()//2,200))
   bl=settings.get("best_level",1)
   if bl>1:
       bs=small_font.render(f"Best: Level {bl} — {LEVELS[bl-1]['name']}",True,GOLD)
       screen.blit(bs,(WIDTH//2-bs.get_width()//2,220))
   opts=[("PLAY [ENTER]",GREEN),("TUTORIAL [T]",CYBER_CYAN),("SETTINGS [S]",ORANGE),("QUIT [Q]",RED)]
   for i,(lbl,col) in enumerate(opts):
       oy=255+i*48
       pygame.draw.rect(screen,(20,20,50),(WIDTH//2-95,oy,190,38),border_radius=10)
       pygame.draw.rect(screen,col,(WIDTH//2-95,oy,190,38),2,border_radius=10)
       txt=font.render(lbl,True,col)
       screen.blit(txt,(WIDTH//2-txt.get_width()//2,oy+7))




# ----------------------------
# tutorial - Jacob
# ----------------------------


TUTORIAL_DATA=[
   {"title":"Who is Bannakaffalatta?","color":BANNA_RED,"body":(
       "Bannakaffalatta is a short Zocci alien from the\n"
       "planet Sto. He appeared in Doctor Who's Christmas\n"
       "Special 'Voyage of the Damned' (2007).\n\n"
       "He wears a dignified black tuxedo and has bright\n"
       "red skin covered in black spiky nodules.\n\n"
       "His secret: he is a CYBERMON — part alien,\n"
       "part machine. His EMP pulse can disable robots!\n\n"
       "Help him climb and escape the crashing Titanic!")},
   {"title":"Controls","color":GREEN,"body":(
       "A / LEFT     Move Left\n"
       "D / RIGHT    Move Right\n"
       "SPACE        Jump\n"
       "             (press again mid-air for Double Jump!)\n\n"
       "E            EMP PULSE - destroys nearby enemies!\n"
       "             Recharges every 5 seconds.\n\n"
       "P            Pause\n"
       "ESC          Back to Title")},
   {"title":"Platforms","color":ORANGE,"body":(
       "GREEN    Normal - safe to land on.\n\n"
       "BLUE     Moving - slides side to side!\n\n"
       "ORANGE   Crumbling - breaks after you land!\n\n"
       "PINK     Bouncy - launches you super high!\n\n"
       "ICY BLUE Icy - very slippery, hard to stop.")},
   {"title":"Enemies","color":PURPLE,"body":(
       "PURPLE SPIKEBALL  - patrols its platform.\n"
       "                    Stomp from above to defeat.\n\n"
       "SILVER ROBOFORM   - chases you when nearby!\n"
       "                    Eyes glow red when alert.\n\n"
       "GOLDEN HOST       - floats down, throws halos!\n"
       "                    Avoid the spinning rings.\n\n"
       "DEBRIS            - falling Titanic wreckage.\n"
       "                    Dodge or use EMP to clear!")},
   {"title":"Power-Ups","color":CYBER_CYAN,"body":(
       "CYAN Wings   - Unlocks Double Jump!\n\n"
       "GOLD Shield  - Invincible for 5 seconds.\n"
       "               Destroys enemies on contact!\n\n"
       "ORANGE Bolt  - Speed boost for 5 seconds.\n\n"
       "PURPLE Magnet- Pulls nearby coins toward you!")},
   {"title":"How to Win — 10 Levels!","color":YELLOW,"body":(
       "The Titanic has 10 sections to climb through!\n"
       "Each level gets harder — more enemies, worse\n"
       "platforms, falling debris, and tighter gaps.\n\n"
       "Collect enough coins to clear each level.\n"
       "You have 3 lives per level.\n\n"
       "Level 1:  The Boiler Room  (8 coins)\n"
       "Level 5:  The Ballroom     (52 coins)\n"
       "Level 10: The Escape Pod Bay (152 coins)\n\n"
       "Use [E] EMP when surrounded!")},
]
# Help / instructions screen
def draw_tutorial():
   screen.fill(DARK_PANEL); data=TUTORIAL_DATA[tutorial_page]
   pygame.draw.rect(screen,(30,30,70),(0,0,WIDTH,72))
   pygame.draw.line(screen,data["color"],(0,72),(WIDTH,72),2)
   ts_=font.render(data["title"],True,data["color"])
   screen.blit(ts_,(WIDTH//2-ts_.get_width()//2,20))
   ps=small_font.render(f"Page {tutorial_page+1}/{TUTORIAL_PAGES}",True,GRAY)
   screen.blit(ps,(WIDTH-ps.get_width()-12,50))
   for i,line in enumerate(data["body"].split("\n")):
       col=WHITE if not line.startswith(" ") else (160,160,180)
       screen.blit(small_font.render(line,True,col),(40,98+i*27))
   pygame.draw.rect(screen,(30,30,70),(0,HEIGHT-58,WIDTH,58))
   pygame.draw.line(screen,(60,60,100),(0,HEIGHT-58),(WIDTH,HEIGHT-58),1)
   if tutorial_page>0:
       screen.blit(font.render("< PREV",True,CYBER_CYAN),(30,HEIGHT-42))
   if tutorial_page<TUTORIAL_PAGES-1:
       nxt=font.render("NEXT >",True,CYBER_CYAN)
       screen.blit(nxt,(WIDTH-nxt.get_width()-30,HEIGHT-42))
   else:
       pl=font.render("LET'S GO! >",True,GREEN)
       screen.blit(pl,(WIDTH-pl.get_width()-30,HEIGHT-42))
   screen.blit(small_font.render("[ESC] Back to Title",True,(90,90,90)),(WIDTH//2-80,HEIGHT-18))




# ----------------------------
# screens - Isla
# ----------------------------
def draw_settings():
   screen.fill(DARK_PANEL)
   pygame.draw.rect(screen,(30,30,70),(0,0,WIDTH,70))
   pygame.draw.line(screen,ORANGE,(0,70),(WIDTH,70),2)
   screen.blit(font.render("SETTINGS",True,ORANGE),(WIDTH//2-50,20))
   oy=130; sel=(settings_option==0)
   pygame.draw.rect(screen,(40,40,80) if sel else(20,20,50),(40,oy,WIDTH-80,58),border_radius=10)
   pygame.draw.rect(screen,GRAY if sel else(40,40,70),(40,oy,WIDTH-80,58),2,border_radius=10)
   screen.blit(font.render("Back",True,WHITE),(65,oy+17))
   screen.blit(small_font.render("ENTER or ESC to go back",True,(80,80,80)),(WIDTH//2-80,HEIGHT-30))


def draw_pause():
   ov=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); ov.fill((0,0,0,170)); screen.blit(ov,(0,0))
   pt=big_font.render("PAUSED",True,CYBER_CYAN); screen.blit(pt,(WIDTH//2-pt.get_width()//2,170))
   lv=get_level()
   screen.blit(small_font.render(f"Level {current_level}: {lv['name']}",True,GRAY),(WIDTH//2-80,240))
   screen.blit(small_font.render(f"Score: {score} / {lv['score_target']}",True,WHITE),(WIDTH//2-55,260))
   for i,lbl in enumerate(PAUSE_OPTIONS):
       oy=285+i*58; sel=(i==pause_option)
       pygame.draw.rect(screen,(40,40,100) if sel else(20,20,50),(WIDTH//2-100,oy,200,44),border_radius=10)
       pygame.draw.rect(screen,CYBER_CYAN if sel else(40,40,80),(WIDTH//2-100,oy,200,44),2,border_radius=10)
       lt=font.render(lbl,True,WHITE if sel else GRAY)
       screen.blit(lt,(WIDTH//2-lt.get_width()//2,oy+10))
   screen.blit(small_font.render("Up/Down navigate  |  ENTER select  |  P resume",True,(80,80,80)),
               (WIDTH//2-120,HEIGHT-28))


def draw_game_over():
   ov=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); ov.fill((0,0,0,185)); screen.blit(ov,(0,0))
   msg=big_font.render("GAME OVER",True,RED); screen.blit(msg,(WIDTH//2-msg.get_width()//2,170))
   lv=get_level()
   screen.blit(med_font.render(f"Fell on Level {current_level}: {lv['name']}",True,(200,140,140)),(WIDTH//2-140,232))
   screen.blit(font.render(f"Score: {score}",True,WHITE),(WIDTH//2-55,290))
   screen.blit(font.render(f"Best: {settings['high_score']}",True,GOLD),(WIDTH//2-45,325))
   pygame.draw.rect(screen,(30,60,30),(WIDTH//2-100,375,200,46),border_radius=10)
   pygame.draw.rect(screen,GREEN,(WIDTH//2-100,375,200,46),2,border_radius=10)
   screen.blit(font.render("[R] Try Again",True,GREEN),(WIDTH//2-62,387))
   pygame.draw.rect(screen,(30,30,60),(WIDTH//2-100,432,200,46),border_radius=10)
   pygame.draw.rect(screen,CYBER_CYAN,(WIDTH//2-100,432,200,46),2,border_radius=10)
   screen.blit(font.render("[ESC] Title",True,CYBER_CYAN),(WIDTH//2-48,444))


def draw_win():
   ov=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); ov.fill((0,0,0,185)); screen.blit(ov,(0,0))
   gw=int(200+math.sin(title_anim*3)*55)
   wt=big_font.render("YOU ESCAPED!",True,(gw,gw,50)); screen.blit(wt,(WIDTH//2-wt.get_width()//2,150))
   screen.blit(med_font.render("All 10 levels cleared!",True,CYBER_CYAN),(WIDTH//2-100,215))
   screen.blit(med_font.render("Bannakaffalatta is PROUD!",True,WHITE),(WIDTH//2-115,248))
   screen.blit(font.render(f"Final Score: {score}",True,WHITE),(WIDTH//2-75,300))
   if score>=settings["high_score"]:
       screen.blit(font.render("NEW BEST!",True,YELLOW),(WIDTH//2-52,336))
   pygame.draw.rect(screen,(30,60,30),(WIDTH//2-100,380,200,46),border_radius=10)
   pygame.draw.rect(screen,GREEN,(WIDTH//2-100,380,200,46),2,border_radius=10)
   screen.blit(font.render("[R] Play Again",True,GREEN),(WIDTH//2-65,392))
   pygame.draw.rect(screen,(30,30,60),(WIDTH//2-100,437,200,46),border_radius=10)
   pygame.draw.rect(screen,CYBER_CYAN,(WIDTH//2-100,437,200,46),2,border_radius=10)
   screen.blit(font.render("[ESC] Title",True,CYBER_CYAN),(WIDTH//2-50,449))




#----------------------------
# input handlers - aiden
# ----------------------------


def handle_settings_input(event):
   global settings_option,game_state
   if event.type==pygame.KEYDOWN:
       if event.key==pygame.K_RETURN or event.key==pygame.K_ESCAPE:
           save_settings(settings); game_state=STATE_TITLE


def handle_pause_input(event):
   global pause_option,game_state
   if event.type==pygame.KEYDOWN:
       if event.key in(pygame.K_UP,pygame.K_w): pause_option=(pause_option-1)%len(PAUSE_OPTIONS)
       elif event.key in(pygame.K_DOWN,pygame.K_s): pause_option=(pause_option+1)%len(PAUSE_OPTIONS)
       elif event.key==pygame.K_RETURN:
           ch=PAUSE_OPTIONS[pause_option]
           if ch=="Resume": game_state=STATE_PLAYING
           elif ch=="Restart Level": reset(level=current_level)
           elif ch=="Quit to Title": game_state=STATE_TITLE
       elif event.key in(pygame.K_p,pygame.K_ESCAPE): game_state=STATE_PLAYING




# ----------------------------
# main loop - Aiden, Functional game loop, Visual design, Ability to play again,
# ----------------------------
while True:
   clock.tick(FPS)
   title_anim+=0.03


   for event in pygame.event.get():
       if event.type==pygame.QUIT:
           save_settings(settings); pygame.quit(); sys.exit()


       if game_state==STATE_TITLE:
           if event.type==pygame.KEYDOWN:
               if event.key==pygame.K_RETURN: reset(level=1)
               elif event.key==pygame.K_t: tutorial_page=0; game_state=STATE_TUTORIAL
               elif event.key==pygame.K_s: settings_option=0; game_state=STATE_SETTINGS
               elif event.key==pygame.K_q: save_settings(settings); pygame.quit(); sys.exit()


       elif game_state==STATE_TUTORIAL:
           if event.type==pygame.KEYDOWN:
               if event.key==pygame.K_ESCAPE: game_state=STATE_TITLE
               elif event.key in(pygame.K_RIGHT,pygame.K_d,pygame.K_RETURN,pygame.K_SPACE):
                   if tutorial_page<TUTORIAL_PAGES-1: tutorial_page+=1
                   else: reset(level=1)
               elif event.key in(pygame.K_LEFT,pygame.K_a):
                   if tutorial_page>0: tutorial_page-=1


       elif game_state==STATE_SETTINGS: handle_settings_input(event)


       elif game_state==STATE_PLAYING:
           if event.type==pygame.KEYDOWN:
               if event.key==pygame.K_p: pause_option=0; game_state=STATE_PAUSED
               elif event.key==pygame.K_ESCAPE: game_state=STATE_TITLE
               elif event.key==pygame.K_r: reset(level=current_level)
               elif event.key==pygame.K_e: trigger_emp()


       elif game_state==STATE_PAUSED: handle_pause_input(event)


       elif game_state==STATE_LEVEL_UP:
           if event.type==pygame.KEYDOWN:
               if event.key==pygame.K_RETURN: reset(level=current_level+1)
               elif event.key==pygame.K_r: reset(level=current_level)
               elif event.key==pygame.K_ESCAPE: game_state=STATE_TITLE


       elif game_state==STATE_GAMEOVER:
           if event.type==pygame.KEYDOWN:
               if event.key==pygame.K_r: reset(level=current_level)
               elif event.key==pygame.K_ESCAPE: game_state=STATE_TITLE


       elif game_state==STATE_WIN:
           if event.type==pygame.KEYDOWN:
               if event.key==pygame.K_r: reset(level=1)
               elif event.key==pygame.K_ESCAPE: game_state=STATE_TITLE


   if game_state==STATE_TITLE: draw_title()
   elif game_state==STATE_TUTORIAL: draw_tutorial()
   elif game_state==STATE_SETTINGS: draw_settings()
   elif game_state==STATE_LEVEL_UP:
       draw_background()
       for p in platforms: p.draw(screen,camera_y)
       draw_level_up()
   elif game_state in(STATE_PLAYING,STATE_PAUSED,STATE_GAMEOVER,STATE_WIN):
       if game_state==STATE_PLAYING: move(); update_world()
       draw_background()
       for p in platforms: p.draw(screen,camera_y)
       for c in coins: draw_coin(c,camera_y)
       for pu in power_ups: pu.draw(screen,camera_y)
       for d in debris: d.draw(screen,camera_y)
       for e in enemies: e.draw(screen,camera_y)
       for p in particles: p.draw(screen,camera_y)
       draw_player(camera_y)
       draw_hud()
       if game_state==STATE_PAUSED: draw_pause()
       elif game_state==STATE_GAMEOVER: draw_game_over()
       elif game_state==STATE_WIN: draw_win()


   pygame.display.update()



