# 📂 BGMI File Copier  
This project contains two Python scripts to help you copy or replicate files based on a reference folder structure.  

## 📌 Folder Setup  
Place everything in one main folder, like this:  

```
BGMI File Copier (only Copy the main required Files)
│── Folder A   (Base reference folder – only files existing here are considered)
│── Folder B   (Source folder – files are taken from here)
│── Folder C   (Output folder – results will be placed here)
│── FilesCopyFromAtoC.py
│── FileStructureCopyFromAtoC.py
│── README.md
```

---

## ⚡ Scripts  

### 1. **FilesCopyFromAtoC.py**  
🔹 Purpose: Copies files from **Folder B** into **Folder C**, but **only if the same file exists in Folder A**.  

✅ Example:  
- If `Folder B/com.pubg.imobile/.../Aim.ini` exists **and** the same path/file exists in `Folder A`,  
  then it will be copied to `Folder C/com.pubg.imobile/.../Aim.ini`.  
- If it doesn’t exist in A → skipped.  

👉 **How to run:**  
1. Make sure you have Python installed.  
2. Double-click `FilesCopyFromAtoC.py` (or run it with `python FilesCopyFromAtoC.py`).  
3. It will automatically detect **Folder A, Folder B, Folder C** (must be named exactly like this).  
4. If **Folder C** does not exist, it will be created automatically.  
5. The script will show which files were copied and which were skipped.  

---

### 2. **FileStructureCopyFromAtoC.py**  
🔹 Purpose: Replicates the **structure and filenames** from **Folder A** into **Folder C**, but creates only **empty placeholder files** (no content).  

✅ Example:  
- If `Folder A/com.pubg.imobile/.../Aim.ini` exists,  
  then an empty file `Folder C/com.pubg.imobile/.../Aim.ini` will be created.  

👉 **How to run:**  
1. Double-click `FileStructureCopyFromAtoC.py` (or run it with `python FileStructureCopyFromAtoC.py`).  
2. It will automatically detect **Folder A** and **Folder C**.  
3. All empty files with the same structure will be created in **C**.  

---

## 🛠 Requirements  
- Python 3.6 or above  
- Works on Windows (tested)  

---

## ⚠️ Notes  
- **Folder names must be exactly:** `Folder A`, `Folder B`, `Folder C`.  
- Place the scripts in the **same directory** as these folders.  
- Do not rename the folders, or the script won’t find them.  
