# Flowchart Collection

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037

Mermaid diagrams: GitHub draws them automatically; or paste the code into https://mermaid.live to export an image.

## 1. Student registration
```mermaid
flowchart TD
    A([Start]) --> B[/"Enter roll number, name, department, email"/]
    B --> C{"Roll number 3-15 letters or digits?"}
    C -- No --> E1["Error: incorrect roll number"]
    C -- Yes --> D{"Roll number already registered?"}
    D -- Yes --> E2["Error: already exists"]
    D -- No --> F{"Name, department, email valid?"}
    F -- No --> E3["Error: invalid value"]
    F -- Yes --> G["Create record with empty marks and attendance"]
    G --> H["Store in memory"]
    H --> I["Append row to students.csv"]
    I --> J["Show: student registered"]
    E1 --> Z([Back to menu])
    E2 --> Z
    E3 --> Z
    J --> Z
```

## 2. Student search
```mermaid
flowchart TD
    A([Start]) --> B[/"Enter roll number"/]
    B --> C{"Correct format?"}
    C -- No --> E1["Error: incorrect roll number"]
    C -- Yes --> D{"Roll number in records?"}
    D -- No --> E2["Error: no student found"]
    D -- Yes --> F["Show student details"]
    E1 --> Z([Back to menu])
    E2 --> Z
    F --> Z
```

## 3. Update record
```mermaid
flowchart TD
    A([Start]) --> B[/"Enter roll number"/]
    B --> C{"Student found?"}
    C -- No --> E1["Error: bad roll number or not found"]
    C -- Yes --> D[/"Enter new name, department, email - blank keeps the old value"/]
    D --> F{"Every new value valid?"}
    F -- No --> E2["Error: record left unchanged"]
    F -- Yes --> G["Replace the fields"]
    G --> H["Rewrite the data files"]
    H --> I["Show: record updated"]
    E1 --> Z([Back to menu])
    E2 --> Z
    I --> Z
```

## 4. Delete record
```mermaid
flowchart TD
    A([Start]) --> B[/"Enter roll number"/]
    B --> C{"Student found?"}
    C -- No --> E1["Error message"]
    C -- Yes --> D{"User confirms deletion? y/n"}
    D -- No --> E2["Show: cancelled"]
    D -- Yes --> F["Remove student, marks and attendance from memory"]
    F --> G["Rewrite the data files"]
    G --> H["Show: record deleted"]
    E1 --> Z([Back to menu])
    E2 --> Z
    H --> Z
```

## 5. Save data
```mermaid
flowchart TD
    A([Start]) --> B["Create data folder if needed"]
    B --> C{"Folder usable?"}
    C -- No --> E["Raise file error - program warns and continues"]
    C -- Yes --> D["For each file: students, marks, attendance"]
    D --> F["Write header and rows to a .tmp file"]
    F --> G{"Write succeeded?"}
    G -- No --> H["Delete .tmp file, raise file error"]
    G -- Yes --> I["Rename .tmp over the real file"]
    I --> J{"More files?"}
    J -- Yes --> D
    J -- No --> K([Done])
    E --> K
    H --> K
```

## 6. Load data
```mermaid
flowchart TD
    A([Start]) --> B{"Each data file exists?"}
    B -- No --> C["Create it with its header row and note a warning"]
    B -- Yes --> D
    C --> D["Read students.csv"]
    D --> E{"Columns correct and file readable?"}
    E -- No --> F["Ignore file, keep a .bad copy, note a warning"]
    E -- Yes --> G["For each row: validate and add student"]
    G --> H{"Row valid?"}
    H -- No --> I["Skip row, note line number"]
    H -- Yes --> J["Student stored"]
    F --> K["Read marks.csv and attendance.csv the same way"]
    I --> K
    J --> K
    K --> L["Keep a .bad copy of any file with skipped rows"]
    L --> M([Return students and warnings])
```

## 7. Generate report card
```mermaid
flowchart TD
    A([Start]) --> B[/"Enter roll number"/]
    B --> C{"Student found?"}
    C -- No --> E["Error message"]
    C -- Yes --> D["Show roll number, name, department, email"]
    D --> F{"Any marks recorded?"}
    F -- No --> G["Show: no marks recorded"]
    F -- Yes --> H["List subjects with marks"]
    H --> I["Total = sum, average = sum / len"]
    I --> J["Highest = max, lowest = min"]
    J --> K["Grade from average, Pass if min >= 40"]
    G --> L["Attendance: present / days = percentage, status"]
    K --> L
    L --> M{"Save to file?"}
    M -- Yes --> N["Write reports/ROLL_report_card.txt"]
    M -- No --> O["Display on screen"]
    E --> Z([End])
    N --> Z
    O --> Z
```

## 8. Marks entry, average and grade
```mermaid
flowchart TD
    A([Start]) --> B[/"Roll number, subjects, marks"/]
    B --> C{"Student found?"}
    C -- No --> E["Error"]
    C -- Yes --> D{"Same number of subjects and marks?"}
    D -- No --> E
    D -- Yes --> F{"Every mark a number from 0 to 100?"}
    F -- No --> E
    F -- Yes --> G["Store pairs made with zip"]
    G --> H["Save data files"]
    H --> I["Average = sum of marks / number of subjects"]
    I --> J{"Average >= 90?"}
    J -- Yes --> O["O"]
    J -- No --> K{">= 80?"}
    K -- Yes --> AP["A+"]
    K -- No --> L{">= 70?"}
    L -- Yes --> AA["A"]
    L -- No --> M{">= 60?"}
    M -- Yes --> BB["B"]
    M -- No --> N{">= 50?"}
    N -- Yes --> CC["C"]
    N -- No --> P{">= 40?"}
    P -- Yes --> DD["D"]
    P -- No --> FF["F"]
```

## 9. Main menu loop
```mermaid
flowchart TD
    A([Start]) --> B["Load saved records, show warnings"]
    B --> C["Show menu"]
    C --> D[/"Enter choice"/]
    D --> E{"Choice 0?"}
    E -- Yes --> Z([Exit])
    E -- No --> F{"Choice in menu?"}
    F -- No --> G["Show: invalid choice"]
    G --> C
    F -- Yes --> H["Run the chosen action"]
    H --> I{"Error raised?"}
    I -- Yes --> J["Show the error message"]
    I -- No --> K["Show the result"]
    J --> C
    K --> C
```
