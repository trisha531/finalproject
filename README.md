# finalproject-Go/No-Go Task - Inhibitory Control
Description- This is a Go/No-Go task made using PsychoPy Coder for a programming final project. The purpose of this task is to measure inhibitory control- the ability for one to pause or suppress actions that does not yield effective results. In this task, the participants will see a colour-filled circle on every trial. Each colour is matched with a ‘go’ and ‘no-go’ instruction. They are instructed to press the space bar to indicate their ‘go’ response and not press anything for the other colour (no-go). The task includes a practice block followed by two main blocks and takes around two minutes in total. The experiment also includes a script to record hits, misses, reaction time in a csv file, cleans the data, and saves a summary table and plot figures.

Background- Inhibitory control is the ability enabling people to hold back on actions that are automatic or do not lead to valuable results. The Go/No-Go task is executed to measure cognitive outcomes like inhibitory control. The extent to which a person shows inhibitory control can be measured by their performance on the task, when pressing on a no-go trial, i.e., a false alarm, could suggest a lack of ability to stop themselves. Inhibitory control is deeply influenced by everyday processes, where bodily functioning can alter or lead to deterioration of cognitive processes. For instance, a meta-analysis that included 24 studies revealed how sleep deprivation had a moderately negative effect on inhibitory control measured using this very task (Choong et al., 2024).

Hypothesis- Participants will show lesser accuracy on the no-go trials when compared to the go trials, as holding a response requires greater inhibitory control.

Task Design: The task lays out two conditions based on the responses of the participant:

A ‘go’stimulus presented when an action is expected /’miss’if no action 2)A‘no-go’ stimulus presented- No action taken/'correct rejection’; falsely responding leads to ‘false alarms’ The counterbalancing in the task includes assigning the colours orange and blue to the go/no go stimulus based on the recorded participant id number: For odd id numbers: Blue is ‘go’ and Orange is ‘no go’ For even id numbers: Orange is ‘go’ and ‘Blue’ is’ no go’ Key responses include: ‘Space’ - indicate ‘go’ responses, start trial, continue trial after break and finish experiment ‘Escape’- quit the experiment
Practice trials: The block for practice contains 4 trials with the coloured circles presented in random order. Structure: Instructions for practice session A fixation cross displayed for 0.5, 0.75, 1.0 or 1.25 sec Orange/Blue circles displayed for 0.8 sec Participant responses (space bar/no key) Feedback for 1 sec ( "Correct!", "Too slow - press SPACE!")

Experimental trials: The experimental trials are 16 in number with 2 blocks, and also includes a short break between these blocks.The participant presses the space bar to continue the experiment after the break. Structure: Text saying the experiment now starts A fixation cross displayed for 0.5, 0.75, 1.0 or 1.25 sec Orange/Blue circles displayed for 0.8 sec Participant responses (space bar/no key) End text- ‘Thank you for taking part in the experiment!..’

Technical details about blocks: The conditions.csv file is used for the trials, that includes the trial type and expected response. The order is shuffled for every participant within each block for every trial. The four fixation cross display times are equally distributed in every block. 

Installation: The experiment uses PsychoPy 2026.2.3 and Python 3.11.
Link to repository for downloading: https://github.com/trisha531/finalproject/tree/main
Install PsychoPy to open the .py file https://www.psychopy.org/download.html

Procedure to run the experiment: Before running the experiment, the conditions csv file will be referred for the trials to be presented, and must be in the same folder as the finalproject_gonogo.py file.
Run the .py script in Psychopy Coder To balance both conditions, each block must contain the same number of go and no-go trials Blocks to be named as practice, main_1 or main_2.

Data Dictionary: 
participant_id-Numeric data used as an identifier for the participant 
session-Numeric data used to identify the number of sessions taken 
go_colour-Colour indicating action or required ‘space’ 
response block- Indicating block type- practice/main 1 before break/main 2 after break 
is_practice-Indicates which trial is practice and which is the experiment 
trial_nr-Overall trial number trial_in_block-Trial number within each block 
trial_type-‘Go’ or ‘no-go’ 
stimulus_colour-Colour that fills the circle 
correct_response-Expected key press by participant 
response -Key response recorded 
rt-Reaction time- seconds within which space bar is pressed once circle appears 
outcome-‘hit’/’miss’/’correct_rejection’/’false alarm’ correct-1 indicates correct response, 0 indicates incorrect response 
iti-Duration at which fixation cross is shown

Procedure to run the analysis: The analysis is embedded in the finalproject_gonogo.py.script and executes after the end of the experiment: The analysis portion of the script: Removes practice trials Records reaction times only for ‘go’ conditions Excludes reaction times that are lesser than 200ms and have more than 3 Standard Deviation. It saves the following files:
results/condition_summary.csv- mean accuracy, SD accuracy and number of participants each of the conditions was presented for.
results/figures/accuracy_by_condition.png- barplot displaying accuracy across both conditions.
results/figures/rt_distribution.png- histogram displaying how frequent the reaction times are.

Results: The results include data from 5 participants recorded under IDs 001-005 condition_summary.csv- [condition_summary.csv](https://github.com/user-attachments/files/36541695/condition_summary.csv)
The conditions summary file generated showcases the summarization of accuracy while performing the task, and records the mean and standard deviation in accuracy across both conditions.

The Accuracy by Condition figure displays accuracy across both ‘go’ and ‘no-go’ conditions. The accuracy was lower on the no-go trials, thereby leaning towards the hypothesis. Two participants showed equal accuracy within a condition, therefore the dots with the same value overlap. - accuracy_by_condition
<img width="640" height="480" alt="accuracy_by_condition" src="https://github.com/user-attachments/assets/f9f45960-b46c-4c23-b2a2-39841cce13de" />

The Distribution of Reaction Times figure displays the correct go responses and their frequencies. The responses yielded an average of 0.48 sec while responding. This shows that the go responses were fast but not speedy to make guesses. - rt_distribution
<img width="554" height="454" alt="rt_distribution" src="https://github.com/user-attachments/assets/2b7742e4-17fa-4e92-afe5-042b3d3b0855" />



References: Choong, S. Y., Byrne, J. E., Drummond, S. P., Rispoli-Yovanovic, M., Jones, A., Lum, J. A., & Staiger, P. K. (2025). A meta-analytic investigation of the effect of sleep deprivation on inhibitory control. Sleep medicine reviews, 80, 102042.
