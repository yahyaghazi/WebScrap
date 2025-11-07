#!/bin/bash

echo "=================================="
echo "🚀 LANCEMENT DE TOUS LES EXERCICES"
echo "=================================="
echo ""

for i in {1..9}; do
    echo "📝 Exercice $i..."
    python "exercice_${i}_"*.py
    echo ""
    echo "✓ Exercice $i terminé"
    echo "---"
    echo ""
    sleep 2
done

echo "=================================="
echo "✅ TOUS LES EXERCICES TERMINÉS !"
echo "=================================="
