document.addEventListener("DOMContentLoaded", () => {
    createFloatingParticles();
});

function createFloatingParticles() {
    const layer = document.createElement("div");
    layer.style.position = "fixed";
    layer.style.top = "0";
    layer.style.left = "0";
    layer.style.width = "100%";
    layer.style.height = "100%";
    layer.style.pointerEvents = "none";
    layer.style.zIndex = "-1";
    document.body.appendChild(layer);

    for (let i = 0; i < 25; i++) {
        const dot = document.createElement("div");
        const size = Math.random() * 10 + 6;
        const duration = Math.random() * 25 + 15;

        dot.style.width = size + "px";
        dot.style.height = size + "px";
        dot.style.borderRadius = "50%";
        dot.style.position = "absolute";
        dot.style.left = Math.random() * 100 + "%";
        dot.style.top = Math.random() * 100 + "%";

        dot.style.background = "radial-gradient(circle, rgba(0,255,255,0.8), rgba(0,150,255,0.2))";
        dot.style.boxShadow = "0 0 15px rgba(0,255,255,0.6)";
        dot.style.opacity = Math.random() * 0.6 + 0.3;

        dot.style.animation = `floatParticle ${duration}s linear infinite`;
        dot.style.animationDelay = `${Math.random() * 10}s`;

        layer.appendChild(dot);
    }

    const style = document.createElement("style");
    style.innerHTML = `
        @keyframes floatParticle {
            0%   { transform: translateY(0) translateX(0); }
            25%  { transform: translateY(-40px) translateX(20px); }
            50%  { transform: translateY(-80px) translateX(-20px); }
            75%  { transform: translateY(-40px) translateX(10px); }
            100% { transform: translateY(0) translateX(0); }
        }
    `;
    document.head.appendChild(style);
}

