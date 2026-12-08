# STACK manual

STACK is a firmware for the M-VAVE FM-1, made by Maker Hip. This manual is for version 4.10-beta.

![The start screen: psychedelic mushrooms drawn in letters](img/cover.png)

## Read this first

- **This is a beta.** Not everything is finished. Some things may go wrong. Please tell us what you find.
- **Do not hold REC when you switch the FM-1 on.** Do not hold OCT− and OCT+ together when you switch it on.
  Those key holds belong to the FM-1's start-up and update system, not to STACK.
- **The loop is gone when you switch off.** It is never saved. To keep it, record it into Burger Studio.
- **Samples sent from Burger Studio may be gone after you switch off.** Send them again if a track shows EMPTY.
- **Your song is saved only when you press SAVE.** STACK never saves by itself.

## The idea

STACK has eight tracks. Each track plays one sound. You pick a track, pick its sound, and play it with the keys.
A 16-step sequencer plays the tracks for you. Press REC and the looper records what you play, on track 8 or 7.

## The play page

![The play page: eight tracks](img/play.png)

This is the page you see after the start. It lists the eight tracks, T1 to T8.

| Control | What it does |
|---|---|
| ALGORITHM knob | Selects the track. It stops at T1 and at T8. |
| PRESETS knob | Changes the sound of the selected track. |
| The keys | Play the selected track. |
| OCT− / OCT+ | Move the keys one octave down or up. They act when you let go. |
| FX + black keys 1–4 | Hold FX and press one of the first four black keys: the pattern goes on from page 1–4 at the next bar. See "Long patterns". |
| K1 PITCH | Tunes the track, in semitones, −24 to +24. |
| K2 FILTER | A DJ filter. Left closes a low-pass. Right opens a high-pass. The middle is OFF. |
| K3 DECAY | How long the sound rings. For a drum: how fast it fades. For a held sound: how fast it lets go. |
| K4 LEVEL | The track's volume. (On the step page K4 picks the page of steps: see "Long patterns".) |
| MASTER | The volume of the FM-1's speaker and headphone jack. |
| PLAY | Starts and stops the sequencer. |
| SELECT knob | The tempo, 40 to 240 BPM. One click is 1 BPM. It works on every page. |
| REC | The looper. Press it and it records at once. See "The looper (REC)". |

### The sound list

All sounds are in one list. The list starts with EMPTY. Then come 69 built-in sounds, in groups: DRUMS, BASS, KEYS,
PAD, LEAD, FX. The last three places are MY 1, MY 2 and MY 3: the samples you send from Burger Studio.

Turn PRESETS slowly to go sound by sound. The list stops at both ends. The bottom line of the screen shows the
group and the place, for example `KEYS 3/15` or `MY 2/3`. While you turn, the top of the screen shows where you
are now: the group and the place, and the sound, for example `FX 2/5 RAIN`. EMPTY has no group: the top says just
`EMPTY`.

Tracks 1 to 6 start with a sound. Tracks 7 and 8 start EMPTY.

All built-in sounds are equally loud. Since 4.06 the noises WIND and RAIN (FX) have no rumble under 150 Hz any more:
before, they held more deep bass than any other sound, and it sat under the whole mix.

### SELECT: the tempo

Turn the SELECT knob to change the tempo. One click is 1 BPM, from 40 to 240. The top of the screen shows the new
tempo for a moment. It is the same tempo as K4 on EDIT page 2, and it works on every page.

When the FM-1 follows a clock from outside, that clock sets the tempo. SELECT then changes nothing, and the screen
says who leads.

## The step page (SEQ)

![The step page](img/steps.png)

Press SEQ to open the step page for the selected track. Press SEQ again to go back.

- The white keys are the steps. Tap a white key to switch a step on or off.
- Hold a step and turn K1 to set its note. A drum always plays its own pitch.
- Press PLAY. The steps that are on play in a loop. The step that sounds lights up.
- A small mark under a step shows where a beat starts.

All eight tracks share the same pattern length. The steps in a bar come from the time signature (EDIT page 2).
K4 picks the page of steps (see "Long patterns"); the step numbers on the screen go on from page to page: page 2's
first step is 17.

## Long patterns (since 4.16)

A pattern can be up to four pages of steps. One page is one bar: 16 steps in 4/4.

- **K4 on the step page picks the page.** The screen shows `PAGE 2/4` (in K4's place). On the play page K4 is
  LEVEL, as always (in 4.16 it picked the page there too).
- **A page you reach for the first time is a copy of the page before it,** for all tracks. Then change it.
- **The pattern is as long as the furthest page you reached.** If you never turn to page 2, the pattern stays 16
  steps. Turn to page 2: 32 steps. All tracks have the same length.
- **Shorter again:** GLO page, K3 LENGTH. The pages you cut are kept, not deleted: make the pattern longer again
  and they come back as they were.
- **LEVEL on the step page:** hold OCT− and turn K4. On the play page K4 alone is LEVEL.

How the pages play is GLO's K2 PLAY MODE:

| PLAY MODE | What plays |
|---|---|
| CHAIN | All pages, one after the other, then page 1 again. Hold FX and press black key 1, 2, 3 or 4: the pattern jumps to that page when the bar ends, and goes on from there. While FX is held, those four black keys play no note. |
| PAGE | Only the page K4 shows, over and over. Turn K4 to another page: it plays when the bar ends. |

- When stopped, FX + a black key picks the page PLAY starts on (CHAIN). Otherwise PLAY starts on page 1 (CHAIN) or
  on the page shown (PAGE).
- A page past LENGTH is not played: FX + its black key says `NOT IN THE PATTERN`.
- The looper, the ARP and the LFOs keep to the bar as before: a page is a bar to them.
- **FX** opens its page when you let it go. If you pressed one of the four black keys while holding it, it does not.

## FX

![The FX page](img/fx.png)

Press FX to open the page (since 4.16 it opens when you let FX go). Press FX again for page 2, the EQ (below). Press
FX once more to go back to the tracks.
The page is one long list of every effect on the track you are on (choose the track first, on the tracks' page). Four
rows show at a time; a bar at the right edge says where you are in the list. Every effect has its own level, and all of
them can play at the same time, mixed together. Each track has its own list.

| Control | What it does |
|---|---|
| ALGORITHM | Moves up and down the list (the lit row). On this page it does not change the track: to go to another track, leave the page first. |
| K1 | The level of the effect on the lit row, from 0 (off) up to FULL. |
| K2 | Its flavour: turn left for the left one, right for the right one (the table below). |

A row with a level above 0 is on. The list is kept by SAVE, every level and every flavour. A song saved before 4.24
with two effect slots loads into the list: each slot's effect at the level its knob stood at.

| Effect | Left | Right |
|---|---|---|
| DELAY | SLAP | LONG (in time with the tempo) |
| ECHO | SHORT | ENDLESS |
| REVERB | ROOM | HALL |
| TAPE SPEED | SLOW | FAST |
| ROBOT | METAL | ROBOT |
| FLANGER | DEEP | SHARP |
| OVERDRIVE | WARM | FUZZ |
| CHORUS | WIDE | WOBBLE |
| LO-FI | VINYL | 8-BIT |

## FX, page 2: EQ

![FX page 2: the EQ](img/eq.png)

Press FX twice to open the EQ: three bands that make the track's low, middle and high louder or softer. Each track
has its own. It works on everything the track plays: your keys, its steps and the loop on T8L or T7L.

| Knob | What it does |
|---|---|
| K1 LOW | The lows, under about 150 Hz: −15 to +6 dB. |
| K2 MID | The middle, around MID FREQ: −15 to +6 dB. |
| K3 MID FREQ | Where the middle is: 160 Hz to 6300 Hz. It starts at 1000 Hz. |
| K4 HIGH | The highs, over about 5000 Hz: −15 to +6 dB. |

0 dB is off. When all three are at 0 dB the track sounds exactly as without an EQ. The EQ comes after the FILTER and
before the effects. SAVE keeps it. A song saved before 4.06 loads with the EQ off.

## ENV

![The ENV page](img/env.png)

Press ENV to open the page. Press ENV again to go back. It shapes the selected track.

| Knob | What it does |
|---|---|
| K1 ATTACK | How slowly the sound fades in. 0 is at once. |
| K2 RELEASE | How long the sound rings after you let go. AUTO follows DECAY. |
| K3 SUSTAIN | The level a held sound settles at. Drums do not use it. |
| K4 VELOCITY | How much a harder press plays louder. 0 is always the same. |

## LFO

![The LFO page](img/lfo.png)

Press LFO to open the page. Press LFO again to go back. An LFO is a slow wave that moves one thing. Each track has
one.

| Knob | What it does |
|---|---|
| K1 AMOUNT | How strong. 0 is OFF. |
| K2 RATE | How fast, in time with the tempo: 4 BARS to 1/32. T means triplet. |
| K3 TARGET | PITCH (vibrato), FILTER (wah), LEVEL (tremolo) or PAN (left and right). |
| K4 SHAPE | SINE, TRIANGLE, SQUARE, SAW UP or SAW DOWN. |

PITCH starts again at every note. The other targets follow the bar while the sequencer plays.

## EDIT, page 1

![EDIT page 1](img/edit1.png)

Press EDIT to open page 1. It changes how the selected track plays its sound.

| Knob | What it does |
|---|---|
| K1 START | Where the sound starts, in per cent. |
| K2 REVERSE | ON plays the sound backwards. |
| K3 LOOP | AUTO: a sound with its own loop loops; a drum plays once; any other sound holds while you hold a key (see below). OFF plays it once. ON loops it. |
| K4 LENGTH | How much of the sound plays after START. 100% is to the end. |

**Long notes (LOOP on AUTO).** Hold a key and the note sounds for as long as you hold it, also on sounds that
end by themselves (piano, plucks, bells, some basses and FX, and your own samples MY 1 to 3). When the sound has
played about two thirds of its length, it holds on a short loop there. Let go and the rest of the sound plays out
and fades as RELEASE says. START and LENGTH move the place: a shorter LENGTH holds an earlier, louder part.

- Drums play once, as always.
- Steps of the sequencer play the sound once, as always. Only keys you hold (and the ARP's notes) are held.
- LOOP OFF plays the sound once, also under a held key. A sound that FIT stretches to bars is not held either, nor
  a sound played backwards (REVERSE ON): the screen then says `AUTO: ONCE`.
- A held note has a steady, organ-like tone. It no longer fades by itself, so a piano held for long does not
  sound like a real piano.

Only four notes can play backwards at the same time. On a sample from Burger Studio, EDIT works a moment after the
sample has arrived.

## EDIT, page 2

![EDIT page 2](img/edit2.png)

Press EDIT again to open page 2. Press EDIT once more to go back to the tracks.

| Knob | What it does |
|---|---|
| K1 SWING | Moves every second sixteenth later. 50% is straight. For all tracks. |
| K2 FIT | Makes the sound last 1/4, 1/2, 1, 2 or 4 bars. The pitch changes with the speed. For this track. |
| K3 TIME SIG | 2/4, 3/4, 4/4, 6/8 or 7/8. It sets the number of steps. For all tracks. |
| K4 TEMPO | 40 to 240 BPM. For all tracks. |

The SELECT knob changes the same tempo, on every page.

When the FM-1 follows a clock from outside, that clock sets the tempo and K4 does nothing.

## ARP

![The ARP page](img/arp.png)

Press ARP to open the page. Press ARP again to go back. The arpeggiator plays the keys you hold, one after another.

| Knob | What it does |
|---|---|
| K1 RATE | OFF, or 1/4 to 1/32. T means triplet. OFF plays the keys normally. |
| K2 MODE | UP, DOWN, UP-DOWN, or ORDER (the order you pressed the keys). |
| K3 OCTAVE | 1, 2 or 3 octaves. |
| K4 GATE | How long each note is, 10% to 100% of a step. |

Hold a chord and it runs. Let go and it stops. It runs in time with the sequencer.

## The looper (REC)

![The looper records a layer](img/looper.png)

The looper records what you play and plays it back in a loop, in time with the sequencer. It lives on track 8 or
track 7. The REC button does everything, on every page except GLO. **Recording starts the moment you press REC.**
Nothing waits for a bar, and you do not have to press PLAY first.

1. Select a track to play, for example T1.
2. Press REC and play. If the sequencer is stopped, REC starts it too: bar 1 starts at your press. The REC light
   is on and the top of the screen says `RECORDING LAYER 1`. A bar on the screen runs down: it shows how much
   recording time is left, with the seconds.
3. Press REC again when you are done. The looper makes the loop a whole number of bars long, the number nearest
   to what you played. So the loop stays in time.
   - If that is a little longer than you played, it records on to the end (the REC light blinks, the screen says
     `RECORDING ON TO 2 BARS`) and then plays.
   - If it is a little shorter, the loop is cut there and plays at once.
4. To add a layer, press REC again and play. It records from that moment, on top of the loop. It stops by itself
   after one round of the loop, or when you press REC again. The bar on the screen shows how much of the round is
   left.

| Button | What it does |
|---|---|
| REC | Records a layer, from the press. While it records: ends it. |
| REC held 5 seconds | Clears the whole loop (since 4.17), and the layer the press began with it. |
| GLO held, then OCT− | Removes the last layer at once (or cancels the layer that is recording). Only one layer can be removed. Nothing is said on the screen. |

While a layer records on the TRACKS page, the track list gives way to a big recording panel: `REC` and the layer
number, the seconds left, and a graph of what you record as it comes in, with a line at each bar. When you press
REC to end a first layer, an orange line shows where it will stop. At the top of the screen a thick red bar shows
the time left.

To clear the whole loop: hold REC. After half a second the top of the screen says `HOLD 5 S: CLEAR THE LOOP` and a
bar fills; at 5 seconds the loop is gone and the screen says `LOOP CLEARED`. The music plays on. On the GLO page REC
is Bluetooth's DISCONNECT instead.

To remove the last layer: hold GLO and press OCT−. The last layer goes at once, with no waiting and no message on
the screen. The music plays on. That OCT− does not change the octave; OCT− without GLO held does, as usual. Holding
GLO also opens the GLO page; press GLO twice more to go back (GLO page 2 is in between).

- **No seam.** What still sounds when a layer ends (the tails of your notes) is laid on the loop where it comes
  round, so the sound runs on through the loop's start without a dip or a click.
- **The loop need not start on the first beat.** It starts where you pressed REC. Because its length is whole
  bars, it comes round at the same place of the bar every time.
- **The length of the loop** is set by the first layer. The shortest loop is 1 bar. Later layers have the same
  length.
- **The memory holds 8 seconds.** At 120 BPM in 4/4 that is 4 bars; at 240 BPM it is 8 bars; at 60 BPM, 2 bars.
  When the memory is full, the first layer stops by itself and the screen says `LOOP FULL`.
- **The sound of the loop.** To hold 8 seconds, the loop is stored compressed. You can hear a little noise with
  the sound, most on bright sounds and cymbals. Bass and soft sounds stay clean.
- Only what you play by hand is recorded. The sequencer's own steps are not recorded.
- The loop records your playing with its effects, as you hear it: the track's FILTER, EQ, FX, LFO and ENV (not
  PERFORM).
- **The loop moves between track 8 and track 7.** The first layer goes to track 8: it shows T8L. Each time a layer
  is in the loop, the loop moves to the other track: 8, then 7, then 8 again, and so on. The screen says
  `LOOP -> T7` (or `LOOP -> T8`). The music does not stop and there is no gap. Your selected track stays selected.
- The track that holds the loop plays the loop. Its own sound and steps are silent then. The track the loop leaves
  plays its own sound and steps again at once. So you can give track 7 and track 8 their own parts: one of them
  plays while the loop is on the other.
- A layer you cancel, or an undo, does not move the loop. When you clear the loop, tracks 7 and 8 both play their
  own sounds again, and the next first layer goes to track 8.
- If the selected track is the one that holds the loop (T8L or T7L), the bottom line of the screen shows `LOOP` and
  its length, for example `LOOP 2 BARS`, where other tracks show their sound's group and place. The keys are
  silent. Play a key there and the screen says `THE LOOP'S TRACK: SELECT ANOTHER` (while a layer records, on the
  bottom line: the top of the screen keeps showing the recording; the same for `NOTHING TO EDIT` and `NOTHING TO FIT`
  on the EDIT pages). Select another track to play.
  Selecting T8L or T7L only to set the loop's LEVEL says nothing.
- While a layer records, the name of a page you open (`EDIT PAGE 2`, `FX PAGE`, `ENV PAGE` and so on) shows on the
  bottom line too, so the top of the screen keeps showing the recording.
- The loop has its own LEVEL: K4 on T8L or T7L sets it, and it stays the same when the loop moves. A new loop starts
  at 80, as loud as you played it. The FILTER, EQ, FX and LFO of the track that holds the loop work on the loop.
- Starting a new layer means the layer before it can no longer be removed.
- If you stop the sequencer while a layer records, that layer is dropped.
- When the FM-1 follows a clock (`CLOCK: BURGER` or `CLOCK: BT`), the clock starts the sequencer. REC while it is
  stopped records nothing; the screen says `REC: THE CLOCK MUST RUN FIRST`.
- The loop is gone when you switch off.
- If you change the tempo or the time signature, the loop no longer fits. The screen says `LOOP OUT OF TIME`.
  Clear the loop and record it again.

## PERFORM (hold SEL)

![PERFORM: the sixteen keys and their effects](img/perform.png)

Hold SEL. The screen shows the sixteen white keys and the effect on each. While you hold SEL, a white key is an
effect on everything you hear, on all tracks at once. Hold the key: the effect is on. Let go: it is gone.

| Key | Effect | What you hear |
|---|---|---|
| 1 | REPEAT 1/8 | The last eighth note, again and again. |
| 2 | REPEAT 1/16 | The last sixteenth, again and again. |
| 3 | REPEAT 1/32 | A very short piece, again and again. |
| 4 | REVERSE | The music backwards, piece by piece. |
| 5 | FREEZE | A short moment held as one long sound. |
| 6 | TAPE STOP | Everything slows down and stops. Let go and it runs up again. |
| 7 | LOW-PASS | Dark and muffled. |
| 8 | HIGH-PASS | Thin, no bass. |
| 9 | FLANGER | A fast sweeping jet sound. |
| 10 | PHASER | A slow sweep. |
| 11 | ROBOT | A metal robot voice on everything. |
| 12 | LO-FI | Rough and crunchy. |
| 13 | REVERB THROW | Everything goes into a big hall. |
| 14 | ECHO THROW | Everything goes into a long echo. |
| 15 | OCT DOWN | Everything one octave lower. |
| 16 | GATE | Chopped in time: on and off every sixteenth. |

- While you hold SEL the keys play no notes. Nothing is sent and nothing is recorded.
- You can hold several keys. Different effects add up.
- Keys 1 to 5 share one memory. Only one of them plays: the last one you pressed.
- REPEAT and REVERSE start on the next step while the sequencer plays.
- The effects follow the tempo.
- TAPE STOP and OCT DOWN change the notes of the tracks. The loop keeps its pitch.

**PERFORM and the looper.** Keys 1 to 5 borrow memory from the looper.

- While the looper records a layer, keys 1 to 6 and key 15 wait. They are dim on the screen.
- If you use keys 1 to 5, the looper can no longer remove its last layer (GLO held, then OCT−). The screen tells
  you once: `PERFORM USED THE UNDO LAYER`. The loop itself is safe. An undo after that does nothing. The next layer
  can be removed again.

**LATCH.** On the GLO page, K4 sets PERFORM LATCH to ON or OFF. It starts OFF.

- With LATCH ON, hold SEL and press a key once: the effect stays on, also after you let go of SEL. Press the key
  again (with SEL) to switch it off.
- The top of the screen shows which effects are on, for example `REVERSE +2`.
- SEL and OCT− together switch all effects off.
- LATCH itself is saved by SAVE. The effects are never saved: after a restart they are all off.

## GLO: Bluetooth, PLAY MODE, LENGTH and LATCH

![The GLO page](img/glo.png)

Press GLO to open the page. Press GLO again for GLO page 2 (USB, below), and once more to go back.

| Control | What it does |
|---|---|
| K1 BLUETOOTH | ON or OFF. After ON the line says CONNECTED, CONNECTING or WAITING. |
| K2 PLAY MODE | CHAIN or PAGE. See "Long patterns". |
| K3 LENGTH | The pattern's pages, 1 to 4 bars, for all tracks. Pages cut are kept. |
| REC | Disconnects Bluetooth. The FM-1 can then be found again. |
| K4 PERFORM LATCH | ON or OFF. See PERFORM. |

Over Bluetooth the FM-1 sends its key notes and its clock, and it plays notes it receives. A small `BT` in the top
of the screen shows that something is connected. Samples and audio need the USB cable.

### GLO page 2: USB, SLAVE or MOTHER

| Control | What it does |
|---|---|
| K1 USB | SLAVE (the start): the USB port is a device, as always: a tablet or computer (Burger Studio) leads it. MOTHER: the port is a MIDI host and the FM-1 leads the MIDI device on it, for example a second FM-1 set to SLAVE. |
| K2 USB NOTES | OFF (the start): a SLAVE sends no notes over USB. ON: a SLAVE sends the notes of its keys and of its pattern over USB as well, for example to Burger Studio's ROUTE A → B, which passes them on to another device. A MOTHER always sends them. |

As a MOTHER the FM-1 sends its clock, Start and Stop, the notes of its keys and the notes of its pattern to the device
(track 1 is MIDI channel 1, track 2 channel 2, and so on). It does not follow a clock that device sends. Notes that
come back from the device play the selected track.

- The FM-1 gives the port no power: use a powered hub or adapter. The screen says `NEEDS POWER`, `DEVICE CONNECTED` or
  `NOT A MIDI DEVICE`.
- While it is a MOTHER there is no computer on the port: samples, USB audio, backup and the FM Monitor in Burger Studio
  wait until you turn K1 back to SLAVE.
- The FM-1 always starts as a SLAVE. As a SLAVE it sends no notes over USB unless K2 USB NOTES is ON, only the clock, as before.

## Clock

The second line of the screen shows who sets the tempo.

- `CLOCK: FM-1`: the FM-1 leads. It sends MIDI clock, Start and Stop over USB and Bluetooth.
- `CLOCK: BURGER`: a clock comes in over USB. The FM-1 follows it.
- `CLOCK: BT`: a clock comes in over Bluetooth. The FM-1 follows it. For the looper, the cable is steadier.

You do not set this on the FM-1. If a clock comes in, the FM-1 follows it. If the clock stops, the FM-1 leads again
after half a second, at the same tempo.

## Samples from Burger Studio

Burger Studio is Maker Hip's app. It sends samples to the FM-1 over the USB cable.

- A sample lands in MY 1, MY 2 or MY 3, at the end of the sound list.
- If track 7 or 8 is empty (and does not hold the loop), the new sample goes there, and the screen tells you.
- A slot that could not be read shows a note in the list, such as `(EMPTY)` or `(BAD …)`.
- When the FM-1's screen shows `SOUND IN BURGER`, the app has muted the FM-1's own speaker and plays the FM-1's
  sound itself.

## VACUUM: the whole song into Burger Studio

Burger Studio can pull your whole STACK song off the FM-1: all eight tracks with their sounds, knobs and steps, the
tempo, the time signature, the swing, the pages (since 4.16; Burger Studio 3.64 reads them), and the loop (and
which track holds it, 7 or 8).

- Connect the FM-1 with the USB cable and press VACUUM FM-1 in the app.
- You do nothing on the FM-1. It works on any page, playing or stopped.
- The FM-1's screen shows `SENDING TO BURGER` while it runs. The music keeps playing.
- Nothing on the FM-1 changes. It sends what is there now, saved or not.
- This is the way to keep a loop: the loop is gone when you switch the FM-1 off.

## SAVE

![SAVED](img/save.png)

Press SAVE to save your song. The screen says `SAVED`.

What is saved: every track's sound and knobs, FX, EQ, ENV, LFO, EDIT, ARP, the steps and their notes on all four
pages, LENGTH and PLAY MODE, the tempo, the time signature, the swing, and Bluetooth on or off. A song saved before
4.16 loads as one page.

What is **not** saved: the loop, and the samples themselves. Tracks 7 and 8 are saved with their own sounds,
knobs and steps, also while the loop is on one of them.

- **Stop first.** While the sequencer plays, the screen says `STOP TO SAVE`. Saving stops the sound for a moment.
- The song loads by itself when you switch on.
- If a saved track used a sample that is no longer there, that track is EMPTY.
- **To clear the saved song:** stop, then hold SAVE for two seconds. A bar fills. Then the screen says
  `SAVED SONG CLEARED` and the FM-1 is as new.
- If you let go of SAVE before the bar is full, nothing is cleared: that is a normal press, and the song is saved.

## MUTE (tap HOME) (since 4.23)

Tap HOME (a quick press; held for half a second it is the mushroom view) and the screen is the MUTE page: the eight
tracks, as on the play page. The black keys 1 to 8 are tracks 1 to 8. Press one and its track is muted (the row says
`MUTE`, the key goes dark); press it again and the track sounds again (the key is lit). Mute any tracks you like, one or
several. Tap HOME again to go back to the tracks.

- A muted track is not stopped: its steps, the clock and its voices go on, only its sound is let down over a few
  milliseconds. When you let it in again it comes in on the beat, where the pattern is by then. The looper's track
  (T8L, T7L) is muted the same way.
- On the MUTE page the keys play no notes. KNOB 1 to 4 are the tracks' knobs, as on the play page.
- Over USB (a MOTHER, or a SLAVE with USB NOTES on) and over Bluetooth, a muted track sends no notes. A note that
  is already on is still let go.
- A mute is not saved: at every start all the tracks sound.
- Made for playing with more than one FM-1: set each one up with its tracks muted, then let the tracks in one by one,
  on each FM-1, when you want them.

## The mushroom view

![The mushroom view: psychedelic mushrooms drawn in letters, with six small coloured equalizers around them](img/city.png)

Hold HOME for half a second (a tap is the MUTE page, above) and the screen shows psychedelic mushrooms, drawn in letters on a dotted ground. It never
appears by itself. (Before 4.11-beta this was a city at night; 4.11-beta showed a face.)

The mushrooms move with the sound. The caps are rings of the rainbow, and the louder the music, the faster the
rainbow turns. When it is silent the colours stand still.

Around the mushrooms stand six small equalizers. Each one is the level of one group of sounds, and each group has its
own colour. The louder the group, the taller the bars. A new hit makes the bars flash white. The group of the selected
track is a little brighter.

| Equalizer | Group | Colour | Which sounds |
|---|---|---|---|
| top left | KICK | sky blue | kicks and toms |
| top right | SNARE | pink | snares, claps and rims |
| middle left | HI-HAT | red | hats, crash and ride |
| middle right | BASS | green | the BASS sounds |
| bottom left | MELODY | yellow | KEYS, PAD and LEAD sounds |
| bottom right | SOUND | purple | FX sounds, other percussion, your samples, the loop |

Across the top: STACK, the version and the tempo.

- Press any button or turn any knob to go back. That first touch only brings the page back. It changes nothing.
- The keys still play while the mushrooms show.
- HOME opens it at any time, on any page, playing or stopped. It stays until you touch something.
- REC is the exception to the first touch: it closes the mushroom view and records at once.
