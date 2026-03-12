const display = document.getElementById('display');
const buttons = document.querySelectorAll('.buttons button');
let current = '';

buttons.forEach(btn => {
    btn.addEventListener('click', () => {
        const val = btn.textContent;
        if (val === '=') {
            if (current.trim() === '') return;
            fetch('/api/calc', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ expression: current })
            })
            .then(res => res.json())
            .then(data => {
                if (data.result !== undefined) {
                    display.value = data.result;
                    current = data.result.toString();
                } else {
                    display.value = 'Error';
                    current = '';
                }
            });
        } else if (val === 'C') {
            current = '';
            display.value = '';
        } else {
            current += val;
            display.value = current;
        }
    });
});
