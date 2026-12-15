# Gambol content

How the words in a gambol interface are written. The tone is friendly and
plain: talk to the person as a capable adult, say what happened and what they
can do next, and never make them feel at fault.

## Language

- Australian English: colour, organise, licence (noun), cancelled, travelled.
- Dates read naturally and unambiguously: "Tue 15 Dec", "15 December 2026",
  "Today", "Tomorrow", "In 3 days". Times follow the user's 12 or 24 hour
  setting. Never write a numeric-only date such as 12/03.
- Numbers: digits for counts ("3 files"), a space before units ("4.2 MB"),
  thin columns of numbers right-aligned with tabular figures.
- Use the person's own words for their things: the folder name, the project
  name, the tag. Quote names that might be mistaken for prose with curly
  quotes: Delete “Taxes 2026”?

## Capitalisation

Sentence case everywhere: page titles, headings, buttons, menu items, labels,
tabs. Capitals only for proper nouns and product names (JiveDrive, rclone,
Gambol). Uppercase section labels are styled by CSS, never typed in capitals.

## Buttons and menu items

- Start with a verb that names the result: "Upload files", "New folder",
  "Mark reviewed", "Copy link". Not "OK", "Yes" or "Submit".
- The confirm button of a dialog repeats the verb of its title: title
  "Delete this folder?", button "Delete folder".
- "Cancel" leaves without changing anything. "Done" closes something whose
  changes are already saved.
- An ellipsis (…) marks a command that asks for more before acting: "Move
  to…", "Share…". It also ends a progress message: "Uploading…", "Saving…".
- Keep labels to one to three words. Put detail in a hint, not the label.

## Feedback

Every action that changes something says that it worked or why it did not.

| Situation                         | Pattern                                                     |
| --------------------------------- | ----------------------------------------------------------- |
| Quick success the user can see    | No message; the change itself is the feedback               |
| Success out of sight, or undoable | Toast: "Moved 3 items to Archive", with "Undo"              |
| Work under way                    | Progress bar or status pill: "Uploading 2 of 5… 40%"        |
| Recoverable failure               | Inline alert near the cause with a retry: "Couldn't load this folder. Retry" |
| Field error                       | Under the field, saying how to fix it: "Enter a name"       |
| Destructive action                | Confirm in a dialog that names the thing and the consequence |

- Errors say what happened and what to do, in that order, without blame or
  jargon: "That link has expired. Ask for a new one." Not "Error 410".
- Never say "successfully": "Folder created", not "Folder successfully
  created".
- Warnings about something that cannot be undone say so plainly: "You won't
  be able to see this secret again."

## Empty states

An empty state has a short title stating the fact and, where there is one,
the action that fills it: "This folder is empty" with "Upload files". A
search with no results echoes the query: No files or folders match “tax”.

## Accessible names

- Icon-only buttons have an `aria-label` that is the same verb phrase a text
  button would use: "More actions for Report.pdf", "Close", "Clear search".
- Link text makes sense out of context; never "click here".
- A status that updates on its own (saving, uploading, polling) sits in an
  element with `role="status"` so it is announced politely.
