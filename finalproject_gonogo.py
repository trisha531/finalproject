from psychopy.gui import DlgFromDict
from psychopy.visual import Window, TextStim, Circle
from psychopy.core import Clock, quit, wait
from psychopy.hardware.keyboard import Keyboard
import random
import pandas as pd
import os
import matplotlib.pyplot as plt
import glob




#  SETTINGS
FINALPROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))
CONDITIONS_FILE = os.path.join(FINALPROJECT_FOLDER, "conditions.csv")   
DATA_FOLDER = os.path.join(FINALPROJECT_FOLDER, "data") 
RESULTS_FOLDER = os.path.join(FINALPROJECT_FOLDER, "results")
FIGURES_FOLDER = os.path.join(RESULTS_FOLDER, "figures")

os.makedirs(DATA_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)
os.makedirs(FIGURES_FOLDER, exist_ok=True)

BLOCKS = ["practice", "main_1", "main_2"]   #as mentioned in conditions.csv file  
RESPONSE_KEY = "space"
RESPONSE_WINDOW = 0.8   #time under which response is collected 
FEEDBACK_TIME  = 1.0   
ITI_OPTIONS    = [0.5, 0.75, 1.0, 1.25]
COLOURS        = {"BLUE": "#2F6FB0", "ORANGE": "#E08A3C"}
CIRCLE_RADIUS = 0.1
FEEDBACK_TEXT = {"hit": "Correct!", "correct_rejection": "Correct!", "miss": "Too slow - press SPACE!", "false_alarm": "Wrong - do not press!"}

# PARTICIPANT INFO
exp_info = {'participant_id': '001', 'session': '1' }
dlg = DlgFromDict(exp_info)

if not dlg.OK:
    print("User pressed 'Cancel'!")
    quit()
    
participant_id = exp_info['participant_id']
session= exp_info['session']

if int(participant_id) % 2 == 1:  #even-odd counterbalanicng
    GO_COLOUR, NOGO_COLOUR = "BLUE", "ORANGE"
else:
    GO_COLOUR, NOGO_COLOUR = "ORANGE", "BLUE"

filename = os.path.join(DATA_FOLDER, f"GNG_{participant_id}_s{session}.csv")
conditions = pd.read_csv(CONDITIONS_FILE)
results = pd.DataFrame(columns=["participant_id", "session", "go_colour", "block", "is_practice", "trial_nr", "trial_in_block", "trial_type", "stimulus_colour", "correct_response", "response", "rt", "outcome", "correct", "iti"])

    
# WINDOW & STIMULI
win = Window(size=(1000, 600), fullscr=False, color="#F7F5F0", units="height")
kb = Keyboard()

fixation = TextStim(win, "+", height=0.08, color="#1D2B3A")
circle   = Circle(win, radius=CIRCLE_RADIUS, fillColor=COLOURS[GO_COLOUR])
feedback = TextStim(win, "", height=0.05)


def check_escape():
    """Quit but keep the data if ESCAPE is pressed."""
    if kb.getKeys(['escape']):
        results.to_csv(filename, index=False)
        win.close()
        quit()


#INSTRUCTIONS
instruct = TextStim(win, height=0.035, color="#1D2B3A", text=
    "You will see a circle in the middle of the screen for less than a second.\n\n"
    f"If the circle is {GO_COLOUR}, press SPACE as fast as you can.\n"
    f"If the circle is {NOGO_COLOUR}, do NOT press anything\n\n"
    "Try not to make mistakes\n\n"
    "Hereis a short practice session.\n\n"
    "Press SPACE to start the practice session.")
instruct.draw()
win.flip()
keys = kb.waitKeys(keyList=['space', 'escape'], waitRelease=False)
if 'escape' in keys:
    win.close()
    quit()


#TRIAL LOOP
trial_clock = Clock()
trial_nr = 0

for block_name in BLOCKS:
    is_practice = (block_name == "practice")

   
    if block_name == "main_1":
        message = TextStim(win, height=0.035, color="#1D2B3A", text=
            "Practice is done!\n\n"
            "Welcome to the actual experiment.\n\n"
            f"{GO_COLOUR} circle = press SPACE\n"
            f"{NOGO_COLOUR} circle = do NOT press\n\n"
            "Press SPACE to start.")
        message.draw()
        win.flip()
        keys = kb.waitKeys(keyList=['space', 'escape'], waitRelease=False)
        if 'escape' in keys:
            win.close()
            quit()
    elif block_name == "main_2":
        message = TextStim(win, height=0.035, color="#1D2B3A", text=
            "Take a Small break.\n\n"
            f"{GO_COLOUR} circle = press SPACE\n"
            f"{NOGO_COLOUR} circle = do NOT press\n\n"
            "Press SPACE to continue.")
        message.draw()
        win.flip()
        keys = kb.waitKeys(keyList=['space', 'escape'], waitRelease=False)
        if 'escape' in keys:
            win.close()
            quit()

    
   
    block_trials = conditions[conditions['block'] == block_name].sample(frac=1)

    
    ITI_list = ITI_OPTIONS * ((len(block_trials) + 3) // 4)
    random.shuffle(ITI_list)

    i = 0

    for idx, trial in block_trials.iterrows():
        trial_nr += 1
        trial_type = trial['trial_type']

        if trial_type == 'go':
            stimulus_colour = GO_COLOUR
        else:
            stimulus_colour = NOGO_COLOUR

      
        fixation.draw()
        win.flip()
        wait(ITI_list[i])
        check_escape()

        
        circle.fillColor = COLOURS[stimulus_colour]
        circle.draw()
        win.flip()
        kb.clearEvents()
        trial_clock.reset()

        response = None
        rt = float('nan')

        while trial_clock.getTime() < RESPONSE_WINDOW:
            circle.draw()
            win.flip()
            keys = kb.getKeys([RESPONSE_KEY], waitRelease=False)
            check_escape()

            if keys and response is None:
                response = RESPONSE_KEY
                rt = trial_clock.getTime()

     
        if trial_type == 'go':
            if response is None:
                outcome = 'miss'
            else:
                outcome = 'hit'
        else:
            if response is None:
                outcome = 'correct_rejection'
            else:
                outcome = 'false_alarm'

        if outcome == 'hit' or outcome == 'correct_rejection':
            correct = 1
        else:
            correct = 0

        
        win.flip()

        if is_practice:
            feedback.text = FEEDBACK_TEXT[outcome]

            if correct == 1:
                feedback.color = "#2E8B57"
            else:
                feedback.color = "#C0392B"

            feedback.draw()
            win.flip()
            wait(FEEDBACK_TIME)

      
        if response is None:
            response_saved = 'none'
        else:
            response_saved = response

        row = [participant_id, session, GO_COLOUR, block_name,int(is_practice), trial_nr, i + 1, trial_type, stimulus_colour, trial['correct_response'],response_saved, rt, outcome, correct, ITI_list[i]]

        results.loc[len(results)] = row
        results.to_csv(filename, index=False)
        print(f"Saved trial {trial_nr} to: {os.path.abspath(filename)}")

        i = i + 1



saved = pd.read_csv(filename)
main = saved[saved['is_practice'] == 0]
go   = main[main['trial_type'] == 'go']
nogo = main[main['trial_type'] == 'nogo']
hits = go[go['outcome'] == 'hit']

print(f"Hit rate (go): {(go['outcome'] == 'hit').mean():.2f}  "
      f"False alarm rate (no-go): {(nogo['outcome'] == 'false_alarm').mean():.2f}  "
      f"Mean RT on hits: {hits['rt'].mean():.3f} s")
print(f"Data saved to {filename}")

end_txt = TextStim(win, height=0.04, color="#1D2B3A", wrapWidth=1.2, text=
    "Thank you for taking part in this experiment!\n\n"
    f"You responded correctly on {main['correct'].mean() * 100:.0f}% of the trials.\n\n"
    f"Your participant ID is: {participant_id}\n\n"
    "Press SPACE to complete and exit.")
    
end_txt.draw()
win.flip()
kb.waitKeys(keyList=['space', 'escape'], waitRelease=False)

win.close()


#ANALYSIS
files = glob.glob(os.path.join(DATA_FOLDER, "GNG_*.csv"))

all_data = pd.DataFrame()

for file in files:
    participant_data = pd.read_csv(file)
    all_data = pd.concat([all_data, participant_data], ignore_index=True)

#excluding practice trials
all_data = all_data[all_data['is_practice'] == 0]


all_data['rt'] = pd.to_numeric(all_data['rt'], errors='coerce')




participant_summary = all_data.groupby(['participant_id', 'session', 'trial_type'])['correct'].mean().reset_index()


condition_summary = participant_summary.groupby('trial_type')['correct'].agg(['mean', 'std', 'count']).reset_index() #mean and sd for each condition

condition_summary.columns = ['condition', 'mean_accuracy', 'sd_accuracy', 'n_participants']


condition_summary.to_csv(os.path.join(RESULTS_FOLDER, "condition_summary.csv"), index=False)

print("\nAccuracy summary:")
print(condition_summary)


#plotting figures 
plt.figure()

conditions_list = ['go', 'nogo']
means = []
errors = []

for i in range(len(conditions_list)):
    condition_data = participant_summary[participant_summary['trial_type'] == conditions_list[i]]
    means.append(condition_data['correct'].mean())
    errors.append(condition_data['correct'].std())

plt.bar(['Go', 'No-Go'],means,yerr=errors,capsize=5,label='Group mean')


for i in range(len(conditions_list)):
    condition_data = participant_summary[participant_summary['trial_type'] == conditions_list[i]]
    plt.scatter([i] * len(condition_data), condition_data['correct'],label='Individual participants' if i == 0 else '')

plt.xlabel("Condition")
plt.ylabel("Mean accuracy (proportion correct)")
plt.title("Accuracy by Condition")
plt.ylim(0, 1.4)     
plt.yticks([0, 0.2, 0.4, 0.6, 0.8, 1])
plt.legend()

plt.savefig(os.path.join(FIGURES_FOLDER,"accuracy_by_condition.png"))





correct_go = all_data[(all_data['trial_type'] == 'go') &(all_data['outcome'] == 'hit')].copy()

#remvoing rts that are too low
correct_go = correct_go[correct_go['rt'] >= 0.2]


rt_mean = correct_go.groupby(['participant_id', 'session'])['rt'].transform('mean')

rt_sd = correct_go.groupby(['participant_id', 'session'])['rt'].transform('std')

#remvoing rts with more than 3 sd
correct_go = correct_go[(rt_sd.isna()) | ((correct_go['rt'] >= rt_mean - 3 * rt_sd) & (correct_go['rt'] <= rt_mean + 3 * rt_sd))]


plt.figure()

plt.hist(correct_go['rt'].dropna(),bins=10,label='Correct Go responses')

plt.xlabel("Reaction time (seconds)")
plt.ylabel("Frequency")
plt.title("Distribution of Reaction Times")
plt.legend()

rt_figure = os.path.join(FIGURES_FOLDER, "rt_distribution.png")



plt.savefig(rt_figure, bbox_inches='tight')
print("Reaction-time figure saved:", os.path.abspath(rt_figure))



plt.show()
print("\nAnalysis complete!")
print("Project folder:", FINALPROJECT_FOLDER)
print("Figures saved in results/figures/")

quit()
