import json
import os

files = ['climate_sessions.json', 'cnn_sessions.json', 'iot_sessions.json']
os.makedirs('notebooks', exist_ok=True)

for fname in files:
    if not os.path.exists('data/' + fname): continue
    with open('data/' + fname, 'r', encoding='utf-8') as f:
        sessions = json.load(f)
        
    for i, s in enumerate(sessions):
        for j, ex in enumerate(s.get('examples', [])):
            notebook_content = {
                "cells": [
                    {
                        "cell_type": "markdown",
                        "metadata": {},
                        "source": [f"# {s['title']}\n", f"## {ex['title']}"]
                    },
                    {
                        "cell_type": "code",
                        "execution_count": None,
                        "metadata": {},
                        "outputs": [],
                        "source": [line + "\n" for line in ex['code'].split('\n')]
                    }
                ],
                "metadata": {
                    "kernelspec": {
                        "display_name": "Python 3",
                        "language": "python",
                        "name": "python3"
                    },
                    "language_info": {
                        "name": "python",
                        "version": "3.8"
                    }
                },
                "nbformat": 4,
                "nbformat_minor": 4
            }
            
            # File name pattern: {s['id']}_ex{j+1}.ipynb
            nb_path = f"notebooks/{s['id']}_ex{j+1}.ipynb"
            with open(nb_path, 'w', encoding='utf-8') as f:
                json.dump(notebook_content, f, indent=2, ensure_ascii=False)
                
print("✅ Generated all Jupyter Notebooks in /notebooks")
