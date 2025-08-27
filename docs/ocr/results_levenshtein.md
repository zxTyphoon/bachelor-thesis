```tex
\begin{table}[H]
\centering
\begin{tabular}{l l r r r r}
\hline
\textbf{Datei} & \textbf{Tool} & \textbf{Levenshtein} & \textbf{Truth-Länge} & \textbf{CER} & \textbf{OCR-Accuracy (\%)} \\
\hline
credit-limit\_guideline.txt           & EasyOCR   & 327  & 3611 & 0.0906 & 90.94 \\
credit-limit\_guideline\_f.txt        & EasyOCR   & 333  & 3680 & 0.0905 & 90.95 \\
credit-limit\_guideline\_flowchart.txt & EasyOCR   & 443  & 2907 & 0.1524 & 84.76 \\
credit-limit\_guideline\_flowchart\_f.txt & EasyOCR & 399  & 2875 & 0.1388 & 86.12 \\
payment-terms\_guideline.txt          & EasyOCR   & 394  & 4027 & 0.0978 & 90.22 \\
payment-terms\_guideline\_f.txt       & EasyOCR   & 379  & 3814 & 0.0994 & 90.06 \\
payment-terms\_guideline\_flowchart.txt & EasyOCR & 418  & 3779 & 0.1106 & 88.94 \\
payment-terms\_guideline\_flowchart\_f.txt & EasyOCR & 397  & 3553 & 0.1117 & 88.83 \\
purchasing\_guideline.txt             & EasyOCR   & 414  & 3598 & 0.1151 & 88.49 \\
purchasing\_guideline\_f.txt          & EasyOCR   & 415  & 3585 & 0.1158 & 88.42 \\
purchasing\_guideline\_flowchart.txt  & EasyOCR   & 682  & 2780 & 0.2453 & 75.47 \\
purchasing\_guideline\_flowchart\_f.txt & EasyOCR & 683  & 2776 & 0.2460 & 75.40 \\
travel\_policy.txt                    & EasyOCR   & 423  & 3705 & 0.1142 & 88.58 \\
travel\_policy\_f.txt                 & EasyOCR   & 408  & 3555 & 0.1148 & 88.52 \\
travel\_policy\_flowchart.txt         & EasyOCR   & 455  & 3566 & 0.1276 & 87.24 \\
travel\_policy\_flowchart\_f.txt      & EasyOCR   & 427  & 3431 & 0.1245 & 87.55 \\
\hline
credit-limit\_guideline.txt           & Tesseract & 326  & 3611 & 0.0903 & 90.97 \\
credit-limit\_guideline\_f.txt        & Tesseract & 345  & 3680 & 0.0938 & 90.62 \\
credit-limit\_guideline\_flowchart.txt & Tesseract & 625 & 2907 & 0.2150 & 78.50 \\
credit-limit\_guideline\_flowchart\_f.txt & Tesseract & 595 & 2875 & 0.2070 & 79.30 \\
payment-terms\_guideline.txt          & Tesseract & 453  & 4027 & 0.1125 & 88.75 \\
payment-terms\_guideline\_f.txt       & Tesseract & 437  & 3814 & 0.1146 & 88.54 \\
payment-terms\_guideline\_flowchart.txt & Tesseract & 505 & 3779 & 0.1336 & 86.64 \\
payment-terms\_guideline\_flowchart\_f.txt & Tesseract & 498 & 3553 & 0.1402 & 85.98 \\
purchasing\_guideline.txt             & Tesseract & 488  & 3598 & 0.1356 & 86.44 \\
purchasing\_guideline\_f.txt          & Tesseract & 491  & 3585 & 0.1370 & 86.30 \\
purchasing\_guideline\_flowchart.txt  & Tesseract & 1123 & 2780 & 0.4040 & 59.60 \\
purchasing\_guideline\_flowchart\_f.txt & Tesseract & 1227 & 2776 & 0.4420 & 55.80 \\
travel\_policy.txt                    & Tesseract & 445  & 3705 & 0.1201 & 87.99 \\
travel\_policy\_f.txt                 & Tesseract & 431  & 3555 & 0.1212 & 87.88 \\
travel\_policy\_flowchart.txt         & Tesseract & 494  & 3566 & 0.1385 & 86.15 \\
travel\_policy\_flowchart\_f.txt      & Tesseract & 445  & 3431 & 0.1297 & 87.03 \\
\hline
\end{tabular}
\caption{OCR-Ergebnisse mit Levenshtein-Distanz, CER und OCR-Accuracy}
\label{tab:ocr_results}
\end{table}

```

---------

```tex
\begin{table}[H]
\centering
\begin{tabular}{l r r r r r r}
\hline
\textbf{Tool} & \textbf{Ø Levenshtein} & \textbf{Median} & \textbf{Min} & \textbf{Max} & \textbf{Ø CER} & \textbf{Median CER} \\
\hline
EasyOCR    & 437.31 & 414.50 & 327 & 683  & 0.1309 & 0.1149 \\
Tesseract  & 558.00 & 489.50 & 326 & 1227 & 0.1709 & 0.1346 \\
\hline
\end{tabular}
\caption{Aggregierte OCR-Ergebnisse für EasyOCR und Tesseract (nach Code-Optimierung)}
\label{tab:ocr_results_summary}
\end{table}
```tex