// Konfiguracja
const SQUARES_COUNT = 10;
const MIN_VALUE = 1;
const MAX_VALUE = 99;

// Elementy DOM
const container = document.getElementById('squares-container');
const sortedContainer = document.getElementById('sorted-container');
const resetBtn = document.getElementById('resetBtn');
const revealAllBtn = document.getElementById('revealAllBtn');
const checkBtn = document.getElementById('checkBtn');
const messageDiv = document.getElementById('message');

// Stan aplikacji
let squares = [];
let draggedElement = null;

// Generowanie losowych unikalnych liczb
function generateRandomNumbers(count, min, max) {
    const numbers = new Set();
    while (numbers.size < count) {
        numbers.add(Math.floor(Math.random() * (max - min + 1)) + min);
    }
    return Array.from(numbers);
}

// Tworzenie kwadratów
function createSquares() {
    container.innerHTML = '';
    sortedContainer.innerHTML = '';
    messageDiv.className = 'message';
    messageDiv.style.display = 'none';

    const numbers = generateRandomNumbers(SQUARES_COUNT, MIN_VALUE, MAX_VALUE);

    numbers.forEach((num, index) => {
        const square = document.createElement('div');
        square.className = 'square hidden';
        square.draggable = true;
        square.dataset.value = num;
        square.dataset.index = index;

        const numberSpan = document.createElement('span');
        numberSpan.className = 'number';
        numberSpan.textContent = num;
        square.appendChild(numberSpan);

        // Event listeners
        square.addEventListener('click', handleClick);
        square.addEventListener('dragstart', handleDragStart);
        square.addEventListener('dragend', handleDragEnd);
        square.addEventListener('dragover', handleDragOver);
        square.addEventListener('dragleave', handleDragLeave);
        square.addEventListener('drop', handleDrop);

        container.appendChild(square);
        squares.push(square);
    });
}

// Obsługa kliknięcia - odkrycie liczby
function handleClick(e) {
    const square = e.currentTarget;
    if (square.classList.contains('hidden')) {
        square.classList.remove('hidden');
        square.classList.add('revealed');
    }
}

// Drag & Drop
function handleDragStart(e) {
    draggedElement = e.currentTarget;
    e.currentTarget.classList.add('dragging');
    e.dataTransfer.effectAllowed = 'move';
    e.dataTransfer.setData('text/plain', e.currentTarget.dataset.index);
}

function handleDragEnd(e) {
    e.currentTarget.classList.remove('dragging');
    draggedElement = null;

    // Usunięcie klasy drag-over ze wszystkich elementów
    document.querySelectorAll('.square').forEach(sq => {
        sq.classList.remove('drag-over');
    });

    // Usunięcie klasy drag-over z kontenerów
    container.classList.remove('drag-over-container');
    sortedContainer.classList.remove('drag-over-container');
}

function handleDragOver(e) {
    e.preventDefault();
    e.dataTransfer.dropEffect = 'move';

    const square = e.currentTarget;
    if (square !== draggedElement) {
        square.classList.add('drag-over');
    }
}

function handleDragLeave(e) {
    e.currentTarget.classList.remove('drag-over');
}

function handleDrop(e) {
    e.preventDefault();
    const targetSquare = e.currentTarget;
    targetSquare.classList.remove('drag-over');

    if (draggedElement && draggedElement !== targetSquare) {
        // Znajdź kontenery obu elementów
        const draggedContainer = draggedElement.parentElement;
        const targetContainer = targetSquare.parentElement;

        // Zamiana pozycji elementów
        const allSquares = Array.from(targetContainer.children);
        const targetIndex = allSquares.indexOf(targetSquare);

        if (draggedContainer === targetContainer) {
            // Elementy w tym samym kontenerze - zamiana pozycji
            const draggedIndex = allSquares.indexOf(draggedElement);
            if (draggedIndex < targetIndex) {
                targetContainer.insertBefore(draggedElement, targetSquare.nextSibling);
            } else {
                targetContainer.insertBefore(draggedElement, targetSquare);
            }
        } else {
            // Elementy w różnych kontenerach - przenieś do nowego kontenera
            targetContainer.insertBefore(draggedElement, targetSquare);
        }
    }
}

// Obsługa drag & drop dla kontenerów (pustych obszarów)
function handleContainerDragOver(e) {
    e.preventDefault();
    e.dataTransfer.dropEffect = 'move';
    e.currentTarget.classList.add('drag-over-container');
}

function handleContainerDragLeave(e) {
    // Sprawdź czy opuszczamy kontener (a nie wchodzimy do dziecka)
    if (!e.currentTarget.contains(e.relatedTarget)) {
        e.currentTarget.classList.remove('drag-over-container');
    }
}

function handleContainerDrop(e) {
    e.preventDefault();
    const targetContainer = e.currentTarget;
    targetContainer.classList.remove('drag-over-container');

    // Sprawdź czy upuszczono na kontener, a nie na kwadrat
    if (e.target === targetContainer && draggedElement) {
        targetContainer.appendChild(draggedElement);
    }
}

// Dodaj event listenery dla kontenerów
container.addEventListener('dragover', handleContainerDragOver);
container.addEventListener('dragleave', handleContainerDragLeave);
container.addEventListener('drop', handleContainerDrop);

sortedContainer.addEventListener('dragover', handleContainerDragOver);
sortedContainer.addEventListener('dragleave', handleContainerDragLeave);
sortedContainer.addEventListener('drop', handleContainerDrop);

// Odkrycie wszystkich liczb
function revealAll() {
    document.querySelectorAll('.square').forEach(square => {
        square.classList.remove('hidden');
        square.classList.add('revealed');
    });
}

// Sprawdzenie kolejności (tylko w obszarze "Posortowane")
function checkOrder() {
    const sortedSquares = Array.from(sortedContainer.children);

    // Sprawdzenie czy wszystkie elementy są w obszarze posortowanym
    if (sortedSquares.length !== SQUARES_COUNT) {
        messageDiv.textContent = `⚠️ Przenieś wszystkie elementy do obszaru "Posortowane" (${sortedSquares.length}/${SQUARES_COUNT})`;
        messageDiv.className = 'message error';
        return;
    }

    const values = sortedSquares.map(sq => parseInt(sq.dataset.value));

    // Sprawdzenie czy wszystkie są odkryte
    const allRevealed = sortedSquares.every(sq => sq.classList.contains('revealed'));
    if (!allRevealed) {
        messageDiv.textContent = '⚠️ Najpierw odkryj wszystkie liczby!';
        messageDiv.className = 'message error';
        return;
    }

    // Sprawdzenie czy posortowane rosnąco
    let isSorted = true;
    for (let i = 1; i < values.length; i++) {
        if (values[i] < values[i - 1]) {
            isSorted = false;
            break;
        }
    }

    if (isSorted) {
        messageDiv.textContent = '🎉 Brawo! Liczby są posortowane poprawnie!';
        messageDiv.className = 'message success';

        // Animacja sukcesu
        sortedSquares.forEach((sq, i) => {
            setTimeout(() => {
                sq.classList.add('correct');
            }, i * 100);
        });
    } else {
        messageDiv.textContent = '❌ Liczby nie są jeszcze posortowane. Spróbuj ponownie!';
        messageDiv.className = 'message error';

        // Usunięcie klasy correct
        sortedSquares.forEach(sq => {
            sq.classList.remove('correct');
        });
    }
}

// Reset gry
function reset() {
    squares = [];
    createSquares();
}

// Event listeners dla przycisków
resetBtn.addEventListener('click', reset);
revealAllBtn.addEventListener('click', revealAll);
checkBtn.addEventListener('click', checkOrder);

// Inicjalizacja
createSquares();
