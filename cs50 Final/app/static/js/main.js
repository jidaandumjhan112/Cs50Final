class Switch {
    constructor(elementId, initialState = false, onChange = null) {
        this.element = document.getElementById(elementId);
        this.state = initialState;
        this.onChange = onChange;

        if (this.element) {
            this.render();
            this.element.addEventListener('click', () => this.toggle());
        }
    }

    toggle() {
        this.state = !this.state;
        this.render();
        if (this.onChange) this.onChange(this.state);
    }

    setState(newState) {
        this.state = newState;
        this.render();
    }

    render() {
        // Find the visual switch part inside the container or use the element itself
        const switchVisual = this.element.querySelector('.switch') || this.element;
        if (this.state) {
            switchVisual.classList.add('active');
        } else {
            switchVisual.classList.remove('active');
        }

        // Update any label if it exists
        const label = this.element.querySelector('.switch-value');
        if (label) {
            label.textContent = this.state ? '1' : '0';
        }
    }
}

const LogicGates = {
    AND: (a, b) => a && b,
    OR: (a, b) => a || b,
    XOR: (a, b) => (a && !b) || (!a && b),
    NOT: (a) => !a
};

function updateGateVisual(elementId, state) {
    const el = document.getElementById(elementId);
    if (el) {
        if (state) el.classList.add('active');
        else el.classList.remove('active');
    }
}

// Global helper to init interactive elements based on page
document.addEventListener('DOMContentLoaded', () => {
    console.log('App initialized');
});
