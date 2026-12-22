# Subscription & Recurring Bill Tracker

- Python CLI-based Application.

## About Me

```bash
#################################################################
# Mr.Lyes SEFIANE                                               #
# ID : A00346067                                                #
# Email : lsefiane@mycambrian.ca                                #
# Program : Cybersecurity Graduate Certificate (CSEC)           #
# Institution : Cambrian College of Applied Arts and Technology #
#################################################################              
```

### Copyright © Lyes SEFIANE. All Rights Reserved | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)

[![CC BY-NC-ND 4.0][cc-by-nc-nd-image]][cc-by-nc-nd]

[cc-by-nc-nd]: http://creativecommons.org/licenses/by-nc-nd/4.0/
[cc-by-nc-nd-image]: https://licensebuttons.net/l/by-nc-nd/4.0/88x31.png
[cc-by-nc-nd-shield]: https://img.shields.io/badge/License-CC%20BY--NC--ND%204.0-lightgrey.svg

## Requirements

```bash
Python 3.x.x

Note: my local Python Virtual Environment (.venv) contains the Python 3.14.7 version.
```

# Output

```bash
#Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)] on win32
#Enter "help" below or click "Help" above for more information.
#
#= RESTART: C:\Users\lyess\Documents\Lyes SEFIANE Documents\Canada\Cambrian College of Applied Arts and Technology\Courses\CSC-7300 - Fundamentals of IT\Project\Mr.-Lyes-SEFIANE-A00346067-Subscription-&-Recurring-Bill-Tracker-Python-Project\main.py
#
#=======================================================
#   Welcome to Subscription & Recurring Bill Tracker    
#=======================================================
#Loaded 100 existing subscription(s).
#
#
#=== Subscription & Recurring Bill Tracker ===
#[1] Add a New Subscription
#[2] View All Subscriptions
#[3] View Spending Summary (Monthly & Annually)
#[4] Filter Subscription by Category
#[5] Update Subscription
#[6] Cancel Subscription
#[7] Save & Exit
#Choose an option: 2
#
#=== Display Subscriptions ===
#1. Spotify                            | $13.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2026-12-05
#2. Amazon Prime                       | $9.99     | monthly    | Active     | Shopping           | Next bill: 2026-12-18
#3. Amazon Prime Annual                | $99.00    | annually   | Active     | Shopping           | Next bill: 2027-04-10
#4. Disney+                            | $14.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-15
#5. YouTube Premium                    | $13.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-17
#6. Apple iCloud+ 200GB                | $3.99     | monthly    | Cancelled  | Cloud Storage      | Next bill: 2027-10-04
#7. Google One 2TB                     | $13.99    | monthly    | Active     | Cloud Storage      | Next bill: 2026-12-22
#8. Microsoft 365 Personal             | $79.00    | annually   | Active     | Productivity       | Next bill: 2027-01-22
#9. Adobe Creative Cloud               | $74.99    | monthly    | Active     | Software           | Next bill: 2027-04-04
#10. ChatGPT Plus                       | $20.00    | monthly    | Active     | Software           | Next bill: 2027-09-19
#11. GitHub Copilot                     | $10.00    | monthly    | Cancelled  | Software           | Next bill: 2027-11-03
#12. PlayStation Plus Essential         | $94.99    | annually   | Cancelled  | Gaming             | Next bill: 2027-03-28
#13. Xbox Game Pass Ultimate            | $22.99    | monthly    | Active     | Gaming             | Next bill: 2027-10-03
#14. Nintendo Switch Online             | $24.99    | annually   | Active     | Gaming             | Next bill: 2026-12-09
#15. Crave                              | $19.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-11-28
#16. Audible                            | $14.95    | monthly    | Active     | Entertainment      | Next bill: 2027-05-29
#17. Kindle Unlimited                   | $11.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-23
#18. Dropbox Plus                       | $15.99    | monthly    | Active     | Cloud Storage      | Next bill: 2027-05-27
#19. 1Password                          | $35.88    | annually   | Cancelled  | Security           | Next bill: 2027-01-22
#20. NordVPN                            | $59.88    | annually   | Active     | Security           | Next bill: 2027-01-24
#21. GoodLife Fitness                   | $54.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-05-31
#22. Planet Fitness                     | $15.00    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2026-12-28
#23. Headspace                          | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-09-06
#24. Calm                               | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-06-17
#25. HelloFresh                         | $89.99    | monthly    | Active     | Food & Dining      | Next bill: 2027-09-14
#26. Uber One                           | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-10-23
#27. DoorDash DashPass                  | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-09-27
#28. Costco Gold Star                   | $65.00    | annually   | Active     | Shopping           | Next bill: 2027-12-01
#29. New York Times                     | $17.00    | monthly    | Active     | News               | Next bill: 2026-12-29
#30. The Athletic                       | $71.99    | annually   | Active     | News               | Next bill: 2027-05-03
#31. Medium                             | $5.00     | monthly    | Active     | News               | Next bill: 2027-04-04
#32. Notion Plus                        | $10.00    | monthly    | Active     | Productivity       | Next bill: 2027-06-18
#33. Canva Pro                          | $14.99    | monthly    | Active     | Software           | Next bill: 2027-07-26
#34. Slack Pro                          | $8.75     | monthly    | Active     | Productivity       | Next bill: 2027-02-27
#35. Zoom Pro                           | $15.99    | monthly    | Active     | Productivity       | Next bill: 2027-06-05
#36. Duolingo Super                     | $83.99    | annually   | Active     | Education          | Next bill: 2027-11-14
#37. Coursera Plus                      | $59.00    | monthly    | Active     | Education          | Next bill: 2027-11-30
#38. LinkedIn Premium                   | $39.99    | monthly    | Active     | Education          | Next bill: 2027-10-13
#39. Strava                             | $11.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-09-05
#40. Peloton App                        | $12.99    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2027-02-27
#41. Crunchyroll                        | $9.99     | monthly    | Active     | Entertainment      | Next bill: 2027-06-18
#42. Paramount+                         | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-10-29
#43. Apple TV+                          | $12.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-21
#44. Apple Music                        | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-01-03
#45. Tidal                              | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2026-12-22
#46. ProtonMail Plus                    | $47.88    | annually   | Active     | Security           | Next bill: 2027-06-29
#47. Bitwarden Premium                  | $10.00    | annually   | Active     | Security           | Next bill: 2027-01-08
#48. Evernote Personal                  | $14.99    | monthly    | Active     | Productivity       | Next bill: 2027-09-22
#49. Todoist Pro                        | $48.00    | annually   | Cancelled  | Productivity       | Next bill: 2027-03-24
#50. Netflix #2                         | $16.49    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-06-26
#51. Spotify #2                         | $13.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-17
#52. Amazon Prime #2                    | $9.99     | monthly    | Active     | Shopping           | Next bill: 2027-02-15
#53. Amazon Prime Annual #2             | $99.00    | annually   | Active     | Shopping           | Next bill: 2027-09-19
#54. Disney+ #2                         | $14.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-10-01
#55. YouTube Premium #2                 | $13.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-09-30
#56. Apple iCloud+ 200GB #2             | $3.99     | monthly    | Active     | Cloud Storage      | Next bill: 2027-06-09
#57. Google One 2TB #2                  | $13.99    | monthly    | Cancelled  | Cloud Storage      | Next bill: 2027-02-14
#58. Microsoft 365 Personal #2          | $79.00    | annually   | Active     | Productivity       | Next bill: 2027-01-21
#59. Adobe Creative Cloud #2            | $74.99    | monthly    | Active     | Software           | Next bill: 2027-01-31
#60. ChatGPT Plus #2                    | $20.00    | monthly    | Active     | Software           | Next bill: 2027-10-23
#61. GitHub Copilot #2                  | $10.00    | monthly    | Cancelled  | Software           | Next bill: 2027-11-19
#62. PlayStation Plus Essential #2      | $94.99    | annually   | Active     | Gaming             | Next bill: 2027-10-07
#63. Xbox Game Pass Ultimate #2         | $22.99    | monthly    | Cancelled  | Gaming             | Next bill: 2027-06-21
#64. Nintendo Switch Online #2          | $24.99    | annually   | Cancelled  | Gaming             | Next bill: 2027-10-07
#65. Crave #2                           | $19.99    | monthly    | Active     | Entertainment      | Next bill: 2027-09-02
#66. Audible #2                         | $14.95    | monthly    | Active     | Entertainment      | Next bill: 2027-09-15
#67. Kindle Unlimited #2                | $11.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-19
#68. Dropbox Plus #2                    | $15.99    | monthly    | Active     | Cloud Storage      | Next bill: 2027-11-20
#69. 1Password #2                       | $35.88    | annually   | Active     | Security           | Next bill: 2027-10-30
#70. NordVPN #2                         | $59.88    | annually   | Active     | Security           | Next bill: 2027-02-01
#71. GoodLife Fitness #2                | $54.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-07-16
#72. Planet Fitness #2                  | $15.00    | monthly    | Active     | Health & Fitness   | Next bill: 2027-07-26
#73. Headspace #2                       | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-04-19
#74. Calm #2                            | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-08-22
#75. HelloFresh #2                      | $89.99    | monthly    | Active     | Food & Dining      | Next bill: 2027-10-22
#76. Uber One #2                        | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-10-29
#77. DoorDash DashPass #2               | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-02-22
#78. Costco Gold Star #2                | $65.00    | annually   | Active     | Shopping           | Next bill: 2027-02-26
#79. New York Times #2                  | $17.00    | monthly    | Active     | News               | Next bill: 2027-10-08
#80. The Athletic #2                    | $71.99    | annually   | Active     | News               | Next bill: 2027-08-13
#81. Medium #2                          | $5.00     | monthly    | Active     | News               | Next bill: 2027-02-01
#82. Notion Plus #2                     | $10.00    | monthly    | Active     | Productivity       | Next bill: 2027-05-12
#83. Canva Pro #2                       | $14.99    | monthly    | Active     | Software           | Next bill: 2027-01-04
#84. Slack Pro #2                       | $8.75     | monthly    | Active     | Productivity       | Next bill: 2027-09-22
#85. Zoom Pro #2                        | $15.99    | monthly    | Cancelled  | Productivity       | Next bill: 2027-01-18
#86. Duolingo Super #2                  | $83.99    | annually   | Active     | Education          | Next bill: 2027-01-10
#87. Coursera Plus #2                   | $59.00    | monthly    | Cancelled  | Education          | Next bill: 2027-02-09
#88. LinkedIn Premium #2                | $39.99    | monthly    | Active     | Education          | Next bill: 2027-09-13
#89. Strava #2                          | $11.99    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2027-04-20
#90. Peloton App #2                     | $12.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-03-24
#91. Crunchyroll #2                     | $9.99     | monthly    | Cancelled  | Entertainment      | Next bill: 2027-05-14
#92. Paramount+ #2                      | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-14
#93. Apple TV+ #2                       | $12.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-07-18
#94. Apple Music #2                     | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-05
#95. Tidal #2                           | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-03-31
#96. ProtonMail Plus #2                 | $47.88    | annually   | Active     | Security           | Next bill: 2027-05-28
#97. Bitwarden Premium #2               | $10.00    | annually   | Active     | Security           | Next bill: 2027-10-03
#98. Evernote Personal #2               | $14.99    | monthly    | Active     | Productivity       | Next bill: 2027-10-03
#99. Todoist Pro #2                     | $50.00    | annually   | Cancelled  | Productivity       | Next bill: 2026-13-09
#100. Netflix                            | $17.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-28
#
#=== Subscription & Recurring Bill Tracker ===
#[1] Add a New Subscription
#[2] View All Subscriptions
#[3] View Spending Summary (Monthly & Annually)
#[4] Filter Subscription by Category
#[5] Update Subscription
#[6] Cancel Subscription
#[7] Save & Exit
#Choose an option: 3
#
#=== Spending Summary (Monthly & Annually)
#Monthly Cost: $1295.43, Annual Cost: $15545.18
#
#=== Subscription & Recurring Bill Tracker ===
#[1] Add a New Subscription
#[2] View All Subscriptions
#[3] View Spending Summary (Monthly & Annually)
#[4] Filter Subscription by Category
#[5] Update Subscription
#[6] Cancel Subscription
#[7] Save & Exit
#Choose an option: 4
#
#=== Find Subscription ===
#Please enter a category to filter subscriptions: Security
#1. 1Password                          | $35.88    | annually   | Cancelled  | Security           | Next bill: 2027-01-22
#2. NordVPN                            | $59.88    | annually   | Active     | Security           | Next bill: 2027-01-24
#3. ProtonMail Plus                    | $47.88    | annually   | Active     | Security           | Next bill: 2027-06-29
#4. Bitwarden Premium                  | $10.00    | annually   | Active     | Security           | Next bill: 2027-01-08
#5. 1Password #2                       | $35.88    | annually   | Active     | Security           | Next bill: 2027-10-30
#6. NordVPN #2                         | $59.88    | annually   | Active     | Security           | Next bill: 2027-02-01
#7. ProtonMail Plus #2                 | $47.88    | annually   | Active     | Security           | Next bill: 2027-05-28
#8. Bitwarden Premium #2               | $10.00    | annually   | Active     | Security           | Next bill: 2027-10-03
#
#=== Subscription & Recurring Bill Tracker ===
#[1] Add a New Subscription
#[2] View All Subscriptions
#[3] View Spending Summary (Monthly & Annually)
#[4] Filter Subscription by Category
#[5] Update Subscription
#[6] Cancel Subscription
#[7] Save & Exit
#Choose an option: 7
#Goodbye!
```

# Subscription JSON File
```bash
#[
#    {
#        "name": "Spotify",
#        "cost": 13.99,
#        "cycle": "monthly",
#        "renewal_date": "2026-12-05",
#        "category": "Entertainment",
#        "is_active": false
#    },
#    {
#        "name": "Amazon Prime",
#        "cost": 9.99,
#        "cycle": "monthly",
#        "renewal_date": "2026-12-18",
#        "category": "Shopping",
#        "is_active": true
#    },
#    {
#        "name": "Amazon Prime Annual",
#        "cost": 99.0,
#        "cycle": "annually",
#        "renewal_date": "2027-04-10",
#        "category": "Shopping",
#        "is_active": true
#    },
#    {
#        "name": "Disney+",
#        "cost": 14.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-15",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "YouTube Premium",
#        "cost": 13.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-17",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Apple iCloud+ 200GB",
#        "cost": 3.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-04",
#        "category": "Cloud Storage",
#        "is_active": false
#    },
#    {
#        "name": "Google One 2TB",
#        "cost": 13.99,
#        "cycle": "monthly",
#        "renewal_date": "2026-12-22",
#        "category": "Cloud Storage",
#        "is_active": true
#    },
#    {
#        "name": "Microsoft 365 Personal",
#        "cost": 79.0,
#        "cycle": "annually",
#        "renewal_date": "2027-01-22",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Adobe Creative Cloud",
#        "cost": 74.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-04-04",
#        "category": "Software",
#        "is_active": true
#    },
#    {
#        "name": "ChatGPT Plus",
#        "cost": 20.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-19",
#        "category": "Software",
#        "is_active": true
#    },
#    {
#        "name": "GitHub Copilot",
#        "cost": 10.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-03",
#        "category": "Software",
#        "is_active": false
#    },
#    {
#        "name": "PlayStation Plus Essential",
#        "cost": 94.99,
#        "cycle": "annually",
#        "renewal_date": "2027-03-28",
#        "category": "Gaming",
#        "is_active": false
#    },
#    {
#        "name": "Xbox Game Pass Ultimate",
#        "cost": 22.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-03",
#        "category": "Gaming",
#        "is_active": true
#    },
#    {
#        "name": "Nintendo Switch Online",
#        "cost": 24.99,
#        "cycle": "annually",
#        "renewal_date": "2026-12-09",
#        "category": "Gaming",
#        "is_active": true
#    },
#    {
#        "name": "Crave",
#        "cost": 19.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-28",
#        "category": "Entertainment",
#        "is_active": false
#    },
#    {
#        "name": "Audible",
#        "cost": 14.95,
#        "cycle": "monthly",
#        "renewal_date": "2027-05-29",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Kindle Unlimited",
#        "cost": 11.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-23",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Dropbox Plus",
#        "cost": 15.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-05-27",
#        "category": "Cloud Storage",
#        "is_active": true
#    },
#    {
#        "name": "1Password",
#        "cost": 35.88,
#        "cycle": "annually",
#        "renewal_date": "2027-01-22",
#        "category": "Security",
#        "is_active": false
#    },
#    {
#        "name": "NordVPN",
#        "cost": 59.88,
#        "cycle": "annually",
#        "renewal_date": "2027-01-24",
#        "category": "Security",
#        "is_active": true
#    },
#    {
#        "name": "GoodLife Fitness",
#        "cost": 54.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-05-31",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "Planet Fitness",
#        "cost": 15.0,
#        "cycle": "monthly",
#        "renewal_date": "2026-12-28",
#        "category": "Health & Fitness",
#        "is_active": false
#    },
#    {
#        "name": "Headspace",
#        "cost": 69.99,
#        "cycle": "annually",
#        "renewal_date": "2027-09-06",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "Calm",
#        "cost": 69.99,
#        "cycle": "annually",
#        "renewal_date": "2027-06-17",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "HelloFresh",
#        "cost": 89.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-14",
#        "category": "Food & Dining",
#        "is_active": true
#    },
#    {
#        "name": "Uber One",
#        "cost": 9.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-23",
#        "category": "Food & Dining",
#        "is_active": true
#    },
#    {
#        "name": "DoorDash DashPass",
#        "cost": 9.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-27",
#        "category": "Food & Dining",
#        "is_active": true
#    },
#    {
#        "name": "Costco Gold Star",
#        "cost": 65.0,
#        "cycle": "annually",
#        "renewal_date": "2027-12-01",
#        "category": "Shopping",
#        "is_active": true
#    },
#    {
#        "name": "New York Times",
#        "cost": 17.0,
#        "cycle": "monthly",
#        "renewal_date": "2026-12-29",
#        "category": "News",
#        "is_active": true
#    },
#    {
#        "name": "The Athletic",
#        "cost": 71.99,
#        "cycle": "annually",
#        "renewal_date": "2027-05-03",
#        "category": "News",
#        "is_active": true
#    },
#    {
#        "name": "Medium",
#        "cost": 5.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-04-04",
#        "category": "News",
#        "is_active": true
#    },
#    {
#        "name": "Notion Plus",
#        "cost": 10.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-06-18",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Canva Pro",
#        "cost": 14.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-07-26",
#        "category": "Software",
#        "is_active": true
#    },
#    {
#        "name": "Slack Pro",
#        "cost": 8.75,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-27",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Zoom Pro",
#        "cost": 15.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-06-05",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Duolingo Super",
#        "cost": 83.99,
#        "cycle": "annually",
#        "renewal_date": "2027-11-14",
#        "category": "Education",
#        "is_active": true
#    },
#    {
#        "name": "Coursera Plus",
#        "cost": 59.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-30",
#        "category": "Education",
#        "is_active": true
#    },
#    {
#        "name": "LinkedIn Premium",
#        "cost": 39.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-13",
#        "category": "Education",
#        "is_active": true
#    },
#    {
#        "name": "Strava",
#        "cost": 11.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-05",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "Peloton App",
#        "cost": 12.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-27",
#        "category": "Health & Fitness",
#        "is_active": false
#    },
#    {
#        "name": "Crunchyroll",
#        "cost": 9.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-06-18",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Paramount+",
#        "cost": 10.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-29",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Apple TV+",
#        "cost": 12.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-21",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Apple Music",
#        "cost": 10.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-01-03",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Tidal",
#        "cost": 10.99,
#        "cycle": "monthly",
#        "renewal_date": "2026-12-22",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "ProtonMail Plus",
#        "cost": 47.88,
#        "cycle": "annually",
#        "renewal_date": "2027-06-29",
#        "category": "Security",
#        "is_active": true
#    },
#    {
#        "name": "Bitwarden Premium",
#        "cost": 10.0,
#        "cycle": "annually",
#        "renewal_date": "2027-01-08",
#        "category": "Security",
#        "is_active": true
#    },
#    {
#        "name": "Evernote Personal",
#        "cost": 14.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-22",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Todoist Pro",
#        "cost": 48.0,
#        "cycle": "annually",
#        "renewal_date": "2027-03-24",
#        "category": "Productivity",
#        "is_active": false
#    },
#    {
#        "name": "Netflix #2",
#        "cost": 16.49,
#        "cycle": "monthly",
#        "renewal_date": "2027-06-26",
#        "category": "Entertainment",
#        "is_active": false
#    },
#    {
#        "name": "Spotify #2",
#        "cost": 13.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-17",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Amazon Prime #2",
#        "cost": 9.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-15",
#        "category": "Shopping",
#        "is_active": true
#    },
#    {
#        "name": "Amazon Prime Annual #2",
#        "cost": 99.0,
#        "cycle": "annually",
#        "renewal_date": "2027-09-19",
#        "category": "Shopping",
#        "is_active": true
#    },
#    {
#        "name": "Disney+ #2",
#        "cost": 14.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-01",
#        "category": "Entertainment",
#        "is_active": false
#    },
#    {
#        "name": "YouTube Premium #2",
#        "cost": 13.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-30",
#        "category": "Entertainment",
#        "is_active": false
#    },
#    {
#        "name": "Apple iCloud+ 200GB #2",
#        "cost": 3.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-06-09",
#        "category": "Cloud Storage",
#        "is_active": true
#    },
#    {
#        "name": "Google One 2TB #2",
#        "cost": 13.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-14",
#        "category": "Cloud Storage",
#        "is_active": false
#    },
#    {
#        "name": "Microsoft 365 Personal #2",
#        "cost": 79.0,
#        "cycle": "annually",
#        "renewal_date": "2027-01-21",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Adobe Creative Cloud #2",
#        "cost": 74.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-01-31",
#        "category": "Software",
#        "is_active": true
#    },
#    {
#        "name": "ChatGPT Plus #2",
#        "cost": 20.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-23",
#        "category": "Software",
#        "is_active": true
#    },
#    {
#        "name": "GitHub Copilot #2",
#        "cost": 10.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-19",
#        "category": "Software",
#        "is_active": false
#    },
#    {
#        "name": "PlayStation Plus Essential #2",
#        "cost": 94.99,
#        "cycle": "annually",
#        "renewal_date": "2027-10-07",
#        "category": "Gaming",
#        "is_active": true
#    },
#    {
#        "name": "Xbox Game Pass Ultimate #2",
#        "cost": 22.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-06-21",
#        "category": "Gaming",
#        "is_active": false
#    },
#    {
#        "name": "Nintendo Switch Online #2",
#        "cost": 24.99,
#        "cycle": "annually",
#        "renewal_date": "2027-10-07",
#        "category": "Gaming",
#        "is_active": false
#    },
#    {
#        "name": "Crave #2",
#        "cost": 19.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-02",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Audible #2",
#        "cost": 14.95,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-15",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Kindle Unlimited #2",
#        "cost": 11.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-19",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Dropbox Plus #2",
#        "cost": 15.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-20",
#        "category": "Cloud Storage",
#        "is_active": true
#    },
#    {
#        "name": "1Password #2",
#        "cost": 35.88,
#        "cycle": "annually",
#        "renewal_date": "2027-10-30",
#        "category": "Security",
#        "is_active": true
#    },
#    {
#        "name": "NordVPN #2",
#        "cost": 59.88,
#        "cycle": "annually",
#        "renewal_date": "2027-02-01",
#        "category": "Security",
#        "is_active": true
#    },
#    {
#        "name": "GoodLife Fitness #2",
#        "cost": 54.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-07-16",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "Planet Fitness #2",
#        "cost": 15.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-07-26",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "Headspace #2",
#        "cost": 69.99,
#        "cycle": "annually",
#        "renewal_date": "2027-04-19",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "Calm #2",
#        "cost": 69.99,
#        "cycle": "annually",
#        "renewal_date": "2027-08-22",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "HelloFresh #2",
#        "cost": 89.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-22",
#        "category": "Food & Dining",
#        "is_active": true
#    },
#    {
#        "name": "Uber One #2",
#        "cost": 9.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-29",
#        "category": "Food & Dining",
#        "is_active": true
#    },
#    {
#        "name": "DoorDash DashPass #2",
#        "cost": 9.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-22",
#        "category": "Food & Dining",
#        "is_active": true
#    },
#    {
#        "name": "Costco Gold Star #2",
#        "cost": 65.0,
#        "cycle": "annually",
#        "renewal_date": "2027-02-26",
#        "category": "Shopping",
#        "is_active": true
#    },
#    {
#        "name": "New York Times #2",
#        "cost": 17.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-08",
#        "category": "News",
#        "is_active": true
#    },
#    {
#        "name": "The Athletic #2",
#        "cost": 71.99,
#        "cycle": "annually",
#        "renewal_date": "2027-08-13",
#        "category": "News",
#        "is_active": true
#    },
#    {
#        "name": "Medium #2",
#        "cost": 5.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-01",
#        "category": "News",
#        "is_active": true
#    },
#    {
#        "name": "Notion Plus #2",
#        "cost": 10.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-05-12",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Canva Pro #2",
#        "cost": 14.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-01-04",
#        "category": "Software",
#        "is_active": true
#    },
#    {
#        "name": "Slack Pro #2",
#        "cost": 8.75,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-22",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Zoom Pro #2",
#        "cost": 15.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-01-18",
#        "category": "Productivity",
#        "is_active": false
#    },
#    {
#        "name": "Duolingo Super #2",
#        "cost": 83.99,
#        "cycle": "annually",
#        "renewal_date": "2027-01-10",
#        "category": "Education",
#        "is_active": true
#    },
#    {
#        "name": "Coursera Plus #2",
#        "cost": 59.0,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-09",
#        "category": "Education",
#        "is_active": false
#    },
#    {
#        "name": "LinkedIn Premium #2",
#        "cost": 39.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-09-13",
#        "category": "Education",
#        "is_active": true
#    },
#    {
#        "name": "Strava #2",
#        "cost": 11.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-04-20",
#        "category": "Health & Fitness",
#        "is_active": false
#    },
#    {
#        "name": "Peloton App #2",
#        "cost": 12.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-03-24",
#        "category": "Health & Fitness",
#        "is_active": true
#    },
#    {
#        "name": "Crunchyroll #2",
#        "cost": 9.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-05-14",
#        "category": "Entertainment",
#        "is_active": false
#    },
#    {
#        "name": "Paramount+ #2",
#        "cost": 10.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-11-14",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Apple TV+ #2",
#        "cost": 12.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-07-18",
#        "category": "Entertainment",
#        "is_active": false
#    },
#    {
#        "name": "Apple Music #2",
#        "cost": 10.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-05",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "Tidal #2",
#        "cost": 10.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-03-31",
#        "category": "Entertainment",
#        "is_active": true
#    },
#    {
#        "name": "ProtonMail Plus #2",
#        "cost": 47.88,
#        "cycle": "annually",
#        "renewal_date": "2027-05-28",
#        "category": "Security",
#        "is_active": true
#    },
#    {
#        "name": "Bitwarden Premium #2",
#        "cost": 10.0,
#        "cycle": "annually",
#        "renewal_date": "2027-10-03",
#        "category": "Security",
#        "is_active": true
#    },
#    {
#        "name": "Evernote Personal #2",
#        "cost": 14.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-10-03",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Todoist Pro #2",
#        "cost": 50.0,
#        "cycle": "annually",
#        "renewal_date": "2026-13-09",
#        "category": "Productivity",
#        "is_active": true
#    },
#    {
#        "name": "Netflix",
#        "cost": 17.99,
#        "cycle": "monthly",
#        "renewal_date": "2027-02-28",
#        "category": "Entertainment",
#        "is_active": false
#    }
#]
```

# Subscription and Recurring Bill Tracker Log File

```bash
#2026-12-06 23:42:23,246 | INFO     | Main                 | Subscription & Recurring Bill Tracker application started
#2026-12-06 23:42:23,247 | INFO     | SubscriptionManager  | Adding new subscription: Spotify                            | $13.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2026-12-05.
#2026-12-06 23:42:23,247 | INFO     | SubscriptionManager  | Adding new subscription: Amazon Prime                       | $9.99     | monthly    | Active     | Shopping           | Next bill: 2026-12-18.
#2026-12-06 23:42:23,247 | INFO     | SubscriptionManager  | Adding new subscription: Amazon Prime Annual                | $99.00    | annually   | Active     | Shopping           | Next bill: 2027-04-10.
#2026-12-06 23:42:23,247 | INFO     | SubscriptionManager  | Adding new subscription: Disney+                            | $14.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-15.
#2026-12-06 23:42:23,247 | INFO     | SubscriptionManager  | Adding new subscription: YouTube Premium                    | $13.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-17.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Apple iCloud+ 200GB                | $3.99     | monthly    | Cancelled  | Cloud Storage      | Next bill: 2027-10-04.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Google One 2TB                     | $13.99    | monthly    | Active     | Cloud Storage      | Next bill: 2026-12-22.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Microsoft 365 Personal             | $79.00    | annually   | Active     | Productivity       | Next bill: 2027-01-22.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Adobe Creative Cloud               | $74.99    | monthly    | Active     | Software           | Next bill: 2027-04-04.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: ChatGPT Plus                       | $20.00    | monthly    | Active     | Software           | Next bill: 2027-09-19.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: GitHub Copilot                     | $10.00    | monthly    | Cancelled  | Software           | Next bill: 2027-11-03.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: PlayStation Plus Essential         | $94.99    | annually   | Cancelled  | Gaming             | Next bill: 2027-03-28.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Xbox Game Pass Ultimate            | $22.99    | monthly    | Active     | Gaming             | Next bill: 2027-10-03.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Nintendo Switch Online             | $24.99    | annually   | Active     | Gaming             | Next bill: 2026-12-09.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Crave                              | $19.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-11-28.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Audible                            | $14.95    | monthly    | Active     | Entertainment      | Next bill: 2027-05-29.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Kindle Unlimited                   | $11.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-23.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Dropbox Plus                       | $15.99    | monthly    | Active     | Cloud Storage      | Next bill: 2027-05-27.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: 1Password                          | $35.88    | annually   | Cancelled  | Security           | Next bill: 2027-01-22.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: NordVPN                            | $59.88    | annually   | Active     | Security           | Next bill: 2027-01-24.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: GoodLife Fitness                   | $54.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-05-31.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Planet Fitness                     | $15.00    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2026-12-28.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Headspace                          | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-09-06.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Calm                               | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-06-17.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: HelloFresh                         | $89.99    | monthly    | Active     | Food & Dining      | Next bill: 2027-09-14.
#2026-12-06 23:42:23,248 | INFO     | SubscriptionManager  | Adding new subscription: Uber One                           | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-10-23.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: DoorDash DashPass                  | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-09-27.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Costco Gold Star                   | $65.00    | annually   | Active     | Shopping           | Next bill: 2027-12-01.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: New York Times                     | $17.00    | monthly    | Active     | News               | Next bill: 2026-12-29.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: The Athletic                       | $71.99    | annually   | Active     | News               | Next bill: 2027-05-03.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Medium                             | $5.00     | monthly    | Active     | News               | Next bill: 2027-04-04.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Notion Plus                        | $10.00    | monthly    | Active     | Productivity       | Next bill: 2027-06-18.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Canva Pro                          | $14.99    | monthly    | Active     | Software           | Next bill: 2027-07-26.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Slack Pro                          | $8.75     | monthly    | Active     | Productivity       | Next bill: 2027-02-27.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Zoom Pro                           | $15.99    | monthly    | Active     | Productivity       | Next bill: 2027-06-05.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Duolingo Super                     | $83.99    | annually   | Active     | Education          | Next bill: 2027-11-14.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Coursera Plus                      | $59.00    | monthly    | Active     | Education          | Next bill: 2027-11-30.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: LinkedIn Premium                   | $39.99    | monthly    | Active     | Education          | Next bill: 2027-10-13.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Strava                             | $11.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-09-05.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Peloton App                        | $12.99    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2027-02-27.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Crunchyroll                        | $9.99     | monthly    | Active     | Entertainment      | Next bill: 2027-06-18.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Paramount+                         | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-10-29.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Apple TV+                          | $12.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-21.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Apple Music                        | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-01-03.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Tidal                              | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2026-12-22.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: ProtonMail Plus                    | $47.88    | annually   | Active     | Security           | Next bill: 2027-06-29.
#2026-12-06 23:42:23,249 | INFO     | SubscriptionManager  | Adding new subscription: Bitwarden Premium                  | $10.00    | annually   | Active     | Security           | Next bill: 2027-01-08.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Evernote Personal                  | $14.99    | monthly    | Active     | Productivity       | Next bill: 2027-09-22.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Todoist Pro                        | $48.00    | annually   | Cancelled  | Productivity       | Next bill: 2027-03-24.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Netflix #2                         | $16.49    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-06-26.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Spotify #2                         | $13.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-17.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Amazon Prime #2                    | $9.99     | monthly    | Active     | Shopping           | Next bill: 2027-02-15.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Amazon Prime Annual #2             | $99.00    | annually   | Active     | Shopping           | Next bill: 2027-09-19.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Disney+ #2                         | $14.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-10-01.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: YouTube Premium #2                 | $13.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-09-30.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Apple iCloud+ 200GB #2             | $3.99     | monthly    | Active     | Cloud Storage      | Next bill: 2027-06-09.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Google One 2TB #2                  | $13.99    | monthly    | Cancelled  | Cloud Storage      | Next bill: 2027-02-14.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Microsoft 365 Personal #2          | $79.00    | annually   | Active     | Productivity       | Next bill: 2027-01-21.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Adobe Creative Cloud #2            | $74.99    | monthly    | Active     | Software           | Next bill: 2027-01-31.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: ChatGPT Plus #2                    | $20.00    | monthly    | Active     | Software           | Next bill: 2027-10-23.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: GitHub Copilot #2                  | $10.00    | monthly    | Cancelled  | Software           | Next bill: 2027-11-19.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: PlayStation Plus Essential #2      | $94.99    | annually   | Active     | Gaming             | Next bill: 2027-10-07.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Xbox Game Pass Ultimate #2         | $22.99    | monthly    | Cancelled  | Gaming             | Next bill: 2027-06-21.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Nintendo Switch Online #2          | $24.99    | annually   | Cancelled  | Gaming             | Next bill: 2027-10-07.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Crave #2                           | $19.99    | monthly    | Active     | Entertainment      | Next bill: 2027-09-02.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Audible #2                         | $14.95    | monthly    | Active     | Entertainment      | Next bill: 2027-09-15.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Kindle Unlimited #2                | $11.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-19.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: Dropbox Plus #2                    | $15.99    | monthly    | Active     | Cloud Storage      | Next bill: 2027-11-20.
#2026-12-06 23:42:23,250 | INFO     | SubscriptionManager  | Adding new subscription: 1Password #2                       | $35.88    | annually   | Active     | Security           | Next bill: 2027-10-30.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: NordVPN #2                         | $59.88    | annually   | Active     | Security           | Next bill: 2027-02-01.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: GoodLife Fitness #2                | $54.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-07-16.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Planet Fitness #2                  | $15.00    | monthly    | Active     | Health & Fitness   | Next bill: 2027-07-26.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Headspace #2                       | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-04-19.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Calm #2                            | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-08-22.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: HelloFresh #2                      | $89.99    | monthly    | Active     | Food & Dining      | Next bill: 2027-10-22.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Uber One #2                        | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-10-29.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: DoorDash DashPass #2               | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-02-22.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Costco Gold Star #2                | $65.00    | annually   | Active     | Shopping           | Next bill: 2027-02-26.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: New York Times #2                  | $17.00    | monthly    | Active     | News               | Next bill: 2027-10-08.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: The Athletic #2                    | $71.99    | annually   | Active     | News               | Next bill: 2027-08-13.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Medium #2                          | $5.00     | monthly    | Active     | News               | Next bill: 2027-02-01.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Notion Plus #2                     | $10.00    | monthly    | Active     | Productivity       | Next bill: 2027-05-12.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Canva Pro #2                       | $14.99    | monthly    | Active     | Software           | Next bill: 2027-01-04.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Slack Pro #2                       | $8.75     | monthly    | Active     | Productivity       | Next bill: 2027-09-22.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Zoom Pro #2                        | $15.99    | monthly    | Cancelled  | Productivity       | Next bill: 2027-01-18.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Duolingo Super #2                  | $83.99    | annually   | Active     | Education          | Next bill: 2027-01-10.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Coursera Plus #2                   | $59.00    | monthly    | Cancelled  | Education          | Next bill: 2027-02-09.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: LinkedIn Premium #2                | $39.99    | monthly    | Active     | Education          | Next bill: 2027-09-13.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Strava #2                          | $11.99    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2027-04-20.
#2026-12-06 23:42:23,251 | INFO     | SubscriptionManager  | Adding new subscription: Peloton App #2                     | $12.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-03-24.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Crunchyroll #2                     | $9.99     | monthly    | Cancelled  | Entertainment      | Next bill: 2027-05-14.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Paramount+ #2                      | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-14.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Apple TV+ #2                       | $12.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-07-18.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Apple Music #2                     | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-05.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Tidal #2                           | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-03-31.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: ProtonMail Plus #2                 | $47.88    | annually   | Active     | Security           | Next bill: 2027-05-28.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Bitwarden Premium #2               | $10.00    | annually   | Active     | Security           | Next bill: 2027-10-03.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Evernote Personal #2               | $14.99    | monthly    | Active     | Productivity       | Next bill: 2027-10-03.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Todoist Pro #2                     | $50.00    | annually   | Active     | Productivity       | Next bill: 2026-13-09.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Adding new subscription: Netflix                            | $17.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-02-28.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Successfully loaded 100 subscription(s) from ./subscription.json file. Operations complete.
#2026-12-06 23:42:23,252 | INFO     | SubscriptionManager  | Getting all subscriptions.
#2026-12-06 23:42:23,252 | INFO     | Main                 | Menu started
#2026-12-06 23:42:40,341 | INFO     | SubscriptionMenu     | Option choice: 7
#2026-12-06 23:42:40,344 | INFO     | SubscriptionManager  | Exporting 100 subscriptions to ./subscription.json.
#2026-12-06 23:42:40,344 | INFO     | SubscriptionMenu     | Existing the application. Goodbye!
#2026-12-07 00:01:46,137 | INFO     | Main                 | Subscription & Recurring Bill Tracker application started
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Spotify                            | $13.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2026-12-05.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Amazon Prime                       | $9.99     | monthly    | Active     | Shopping           | Next bill: 2026-12-18.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Amazon Prime Annual                | $99.00    | annually   | Active     | Shopping           | Next bill: 2027-04-10.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Disney+                            | $14.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-15.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: YouTube Premium                    | $13.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-17.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Apple iCloud+ 200GB                | $3.99     | monthly    | Cancelled  | Cloud Storage      | Next bill: 2027-10-04.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Google One 2TB                     | $13.99    | monthly    | Active     | Cloud Storage      | Next bill: 2026-12-22.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Microsoft 365 Personal             | $79.00    | annually   | Active     | Productivity       | Next bill: 2027-01-22.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Adobe Creative Cloud               | $74.99    | monthly    | Active     | Software           | Next bill: 2027-04-04.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: ChatGPT Plus                       | $20.00    | monthly    | Active     | Software           | Next bill: 2027-09-19.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: GitHub Copilot                     | $10.00    | monthly    | Cancelled  | Software           | Next bill: 2027-11-03.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: PlayStation Plus Essential         | $94.99    | annually   | Cancelled  | Gaming             | Next bill: 2027-03-28.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Xbox Game Pass Ultimate            | $22.99    | monthly    | Active     | Gaming             | Next bill: 2027-10-03.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Nintendo Switch Online             | $24.99    | annually   | Active     | Gaming             | Next bill: 2026-12-09.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Crave                              | $19.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-11-28.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Audible                            | $14.95    | monthly    | Active     | Entertainment      | Next bill: 2027-05-29.
#2026-12-07 00:01:46,138 | INFO     | SubscriptionManager  | Adding new subscription: Kindle Unlimited                   | $11.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-23.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Dropbox Plus                       | $15.99    | monthly    | Active     | Cloud Storage      | Next bill: 2027-05-27.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: 1Password                          | $35.88    | annually   | Cancelled  | Security           | Next bill: 2027-01-22.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: NordVPN                            | $59.88    | annually   | Active     | Security           | Next bill: 2027-01-24.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: GoodLife Fitness                   | $54.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-05-31.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Planet Fitness                     | $15.00    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2026-12-28.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Headspace                          | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-09-06.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Calm                               | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-06-17.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: HelloFresh                         | $89.99    | monthly    | Active     | Food & Dining      | Next bill: 2027-09-14.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Uber One                           | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-10-23.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: DoorDash DashPass                  | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-09-27.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Costco Gold Star                   | $65.00    | annually   | Active     | Shopping           | Next bill: 2027-12-01.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: New York Times                     | $17.00    | monthly    | Active     | News               | Next bill: 2026-12-29.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: The Athletic                       | $71.99    | annually   | Active     | News               | Next bill: 2027-05-03.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Medium                             | $5.00     | monthly    | Active     | News               | Next bill: 2027-04-04.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Notion Plus                        | $10.00    | monthly    | Active     | Productivity       | Next bill: 2027-06-18.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Canva Pro                          | $14.99    | monthly    | Active     | Software           | Next bill: 2027-07-26.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Slack Pro                          | $8.75     | monthly    | Active     | Productivity       | Next bill: 2027-02-27.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Zoom Pro                           | $15.99    | monthly    | Active     | Productivity       | Next bill: 2027-06-05.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Duolingo Super                     | $83.99    | annually   | Active     | Education          | Next bill: 2027-11-14.
#2026-12-07 00:01:46,139 | INFO     | SubscriptionManager  | Adding new subscription: Coursera Plus                      | $59.00    | monthly    | Active     | Education          | Next bill: 2027-11-30.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: LinkedIn Premium                   | $39.99    | monthly    | Active     | Education          | Next bill: 2027-10-13.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Strava                             | $11.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-09-05.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Peloton App                        | $12.99    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2027-02-27.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Crunchyroll                        | $9.99     | monthly    | Active     | Entertainment      | Next bill: 2027-06-18.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Paramount+                         | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-10-29.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Apple TV+                          | $12.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-21.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Apple Music                        | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-01-03.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Tidal                              | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2026-12-22.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: ProtonMail Plus                    | $47.88    | annually   | Active     | Security           | Next bill: 2027-06-29.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Bitwarden Premium                  | $10.00    | annually   | Active     | Security           | Next bill: 2027-01-08.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Evernote Personal                  | $14.99    | monthly    | Active     | Productivity       | Next bill: 2027-09-22.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Todoist Pro                        | $48.00    | annually   | Cancelled  | Productivity       | Next bill: 2027-03-24.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Netflix #2                         | $16.49    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-06-26.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Spotify #2                         | $13.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-17.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Amazon Prime #2                    | $9.99     | monthly    | Active     | Shopping           | Next bill: 2027-02-15.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Amazon Prime Annual #2             | $99.00    | annually   | Active     | Shopping           | Next bill: 2027-09-19.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Disney+ #2                         | $14.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-10-01.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: YouTube Premium #2                 | $13.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-09-30.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Apple iCloud+ 200GB #2             | $3.99     | monthly    | Active     | Cloud Storage      | Next bill: 2027-06-09.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Google One 2TB #2                  | $13.99    | monthly    | Cancelled  | Cloud Storage      | Next bill: 2027-02-14.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Microsoft 365 Personal #2          | $79.00    | annually   | Active     | Productivity       | Next bill: 2027-01-21.
#2026-12-07 00:01:46,140 | INFO     | SubscriptionManager  | Adding new subscription: Adobe Creative Cloud #2            | $74.99    | monthly    | Active     | Software           | Next bill: 2027-01-31.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: ChatGPT Plus #2                    | $20.00    | monthly    | Active     | Software           | Next bill: 2027-10-23.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: GitHub Copilot #2                  | $10.00    | monthly    | Cancelled  | Software           | Next bill: 2027-11-19.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: PlayStation Plus Essential #2      | $94.99    | annually   | Active     | Gaming             | Next bill: 2027-10-07.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Xbox Game Pass Ultimate #2         | $22.99    | monthly    | Cancelled  | Gaming             | Next bill: 2027-06-21.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Nintendo Switch Online #2          | $24.99    | annually   | Cancelled  | Gaming             | Next bill: 2027-10-07.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Crave #2                           | $19.99    | monthly    | Active     | Entertainment      | Next bill: 2027-09-02.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Audible #2                         | $14.95    | monthly    | Active     | Entertainment      | Next bill: 2027-09-15.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Kindle Unlimited #2                | $11.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-19.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Dropbox Plus #2                    | $15.99    | monthly    | Active     | Cloud Storage      | Next bill: 2027-11-20.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: 1Password #2                       | $35.88    | annually   | Active     | Security           | Next bill: 2027-10-30.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: NordVPN #2                         | $59.88    | annually   | Active     | Security           | Next bill: 2027-02-01.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: GoodLife Fitness #2                | $54.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-07-16.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Planet Fitness #2                  | $15.00    | monthly    | Active     | Health & Fitness   | Next bill: 2027-07-26.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Headspace #2                       | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-04-19.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Calm #2                            | $69.99    | annually   | Active     | Health & Fitness   | Next bill: 2027-08-22.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: HelloFresh #2                      | $89.99    | monthly    | Active     | Food & Dining      | Next bill: 2027-10-22.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Uber One #2                        | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-10-29.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: DoorDash DashPass #2               | $9.99     | monthly    | Active     | Food & Dining      | Next bill: 2027-02-22.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: Costco Gold Star #2                | $65.00    | annually   | Active     | Shopping           | Next bill: 2027-02-26.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: New York Times #2                  | $17.00    | monthly    | Active     | News               | Next bill: 2027-10-08.
#2026-12-07 00:01:46,141 | INFO     | SubscriptionManager  | Adding new subscription: The Athletic #2                    | $71.99    | annually   | Active     | News               | Next bill: 2027-08-13.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Medium #2                          | $5.00     | monthly    | Active     | News               | Next bill: 2027-02-01.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Notion Plus #2                     | $10.00    | monthly    | Active     | Productivity       | Next bill: 2027-05-12.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Canva Pro #2                       | $14.99    | monthly    | Active     | Software           | Next bill: 2027-01-04.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Slack Pro #2                       | $8.75     | monthly    | Active     | Productivity       | Next bill: 2027-09-22.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Zoom Pro #2                        | $15.99    | monthly    | Cancelled  | Productivity       | Next bill: 2027-01-18.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Duolingo Super #2                  | $83.99    | annually   | Active     | Education          | Next bill: 2027-01-10.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Coursera Plus #2                   | $59.00    | monthly    | Cancelled  | Education          | Next bill: 2027-02-09.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: LinkedIn Premium #2                | $39.99    | monthly    | Active     | Education          | Next bill: 2027-09-13.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Strava #2                          | $11.99    | monthly    | Cancelled  | Health & Fitness   | Next bill: 2027-04-20.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Peloton App #2                     | $12.99    | monthly    | Active     | Health & Fitness   | Next bill: 2027-03-24.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Crunchyroll #2                     | $9.99     | monthly    | Cancelled  | Entertainment      | Next bill: 2027-05-14.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Paramount+ #2                      | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-11-14.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Apple TV+ #2                       | $12.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-07-18.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Apple Music #2                     | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-02-05.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Tidal #2                           | $10.99    | monthly    | Active     | Entertainment      | Next bill: 2027-03-31.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: ProtonMail Plus #2                 | $47.88    | annually   | Active     | Security           | Next bill: 2027-05-28.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Bitwarden Premium #2               | $10.00    | annually   | Active     | Security           | Next bill: 2027-10-03.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Evernote Personal #2               | $14.99    | monthly    | Active     | Productivity       | Next bill: 2027-10-03.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Todoist Pro #2                     | $50.00    | annually   | Active     | Productivity       | Next bill: 2026-13-09.
#2026-12-07 00:01:46,142 | INFO     | SubscriptionManager  | Adding new subscription: Netflix                            | $17.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-02-28.
#2026-12-07 00:01:46,143 | INFO     | SubscriptionManager  | Successfully loaded 100 subscription(s) from ./subscription.json file. Operations complete.
#2026-12-07 00:01:46,143 | INFO     | SubscriptionManager  | Getting all subscriptions.
#2026-12-07 00:01:46,143 | INFO     | Main                 | Menu started
#2026-12-07 00:01:57,553 | INFO     | SubscriptionMenu     | Option choice: 2
#2026-12-07 00:01:57,553 | INFO     | SubscriptionManager  | Displaying 100 subscription(s).
#2026-12-07 00:02:11,271 | INFO     | SubscriptionMenu     | Option choice: 3
#2026-12-07 00:02:11,271 | INFO     | SubscriptionManager  | Filtering subscriptions by status: is_active = True.
#2026-12-07 00:02:11,271 | INFO     | SubscriptionManager  | Getting all subscriptions.
#2026-12-07 00:02:11,271 | INFO     | SubscriptionManager  | Calculated totals: Monthly: $1281.61, Annual: $15379.30 costs.
#2026-12-07 00:02:14,503 | INFO     | SubscriptionMenu     | Option choice: 4
#2026-12-07 00:02:16,024 | INFO     | SubscriptionManager  | Filtering subscriptions by category: Entertainment.
#2026-12-07 00:02:16,024 | INFO     | SubscriptionManager  | Getting all subscriptions.
#2026-12-07 00:02:16,024 | INFO     | SubscriptionManager  | Displaying 24 subscription(s).
#2026-12-07 00:02:30,168 | INFO     | SubscriptionMenu     | Option choice: 6
#2026-12-07 00:02:30,168 | INFO     | SubscriptionManager  | Displaying 100 subscription(s).
#2026-12-07 00:02:33,865 | INFO     | SubscriptionManager  | Getting subscription at index: 99.
#2026-12-07 00:02:33,865 | INFO     | SubscriptionManager  | Cancelled subscription: Netflix                            | $17.99    | monthly    | Cancelled  | Entertainment      | Next bill: 2027-02-28.
#2026-12-07 00:02:40,053 | INFO     | SubscriptionMenu     | Option choice: 7
#2026-12-07 00:02:40,056 | INFO     | SubscriptionManager  | Exporting 100 subscriptions to ./subscription.json.
#2026-12-07 00:02:40,056 | INFO     | SubscriptionMenu     | Existing the application. Goodbye!
```

# Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

Please make sure to update tests as appropriate.