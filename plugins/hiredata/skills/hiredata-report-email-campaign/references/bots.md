# Separating people from machines

Mail security (Microsoft Defender, Proofpoint, Mimecast and the like) can open a message in a
sandbox, load its images and follow its links to check them, often before the person sees it.
The platform flags catch only part of this. Run these checks in order, and treat the timing and
provider patterns below as heuristics to confirm in the data, not as rules.

Contents:

1. The checks
2. Labelling bot activity
3. What to expect per kind of list
4. Patterns seen in earlier campaigns

## 1. The checks

1. **Platform flags.** Exclude `platform_is_bot = 1`, a non-empty `platform_bot_name`,
   `is_machine_open = 1` and `is_mpp_open = 1`. Confirm the field names with capabilities first.
2. **The burst rule for clicks (the strongest signal).** A recipient who clicks **3 or more links
   within about 10 seconds** is very likely a scanner, whatever the time after sending. Scanners
   do not always run at once; some run minutes or hours after delivery. Look for the burst, not
   only the delay.
3. **Supporting signals.** Use these to confirm, not on their own:
   - many "clickers" with the identical browser, OS and device (`platform_browser_name`,
     `platform_os_name`, `platform_device_type`);
   - the same set of links clicked by everyone, often the footer (social icons, homepage) and the
     unsubscribe link;
   - unsubscribe-page visits (`unsubscribe_visit`) far above real unsubscribes;
   - a click within a minute of sending with no open at all.
4. **Scanners also create fake opens.** A sandbox loads the images, which can register as a normal
   open seconds before the burst of clicks. When a recipient is a burst clicker, treat their open
   as automated too and take them out of "Read".
5. **Typo and fake domains.** A click from a misspelt domain (`gmeli.com`, `iclou.com`) with no
   open is rarely a person. Flag it, and list the address for clean-up.
6. **A click without a human open is not suspect by itself.** Apple Mail Privacy Protection and
   some providers' image proxies mark opens as machine or proxy opens, so a real reader can show a
   click with only a machine open. Check opens of any kind before calling a click automated.

## 2. Labelling bot activity

Label everything these checks catch as **Bot activity**, with the reason per recipient ("4 links
in 3 seconds", "automatic open (Apple Mail)", "typo domain"). Show it as described in
[report-structure.md](report-structure.md); never drop it silently.

## 3. What to expect per kind of list

Scanners grow with how corporate the list is. Lists of candidates on consumer mailboxes (Gmail,
Outlook.com) usually have a handful; lists of client contacts at companies can be mostly
scanners. Say which kind of list it is when you present the numbers. On a small list, check every
clicker by hand, because one false clicker changes the follow-up list.

## 4. Patterns seen in earlier campaigns

These show what to look for. They are not figures to quote to a user or put in a report.

- On a partner mail to agencies, one "clicker" clicked the same two links several times within
  seconds of delivery and never opened. Taking it out changed the follow-up list.
- On a candidate newsletter, a few clickers clicked every link within 2 to 3 seconds and a few
  more used typo domains; nearly all other clickers were people, some with only machine opens.
- On a client newsletter, most clickers on the business list clicked every link within 10
  seconds, nearly all with the same browser, and unsubscribe-page visits were many times the real
  unsubscribes. The cleaned click rate was a fraction of the raw one, and the cleaned read rate
  clearly lower.
