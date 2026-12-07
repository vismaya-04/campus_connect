// Auto dismiss alerts after 4 seconds
document.addEventListener('DOMContentLoaded', function () {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transition = 'opacity 0.5s ease';
            setTimeout(() => alert.remove(), 500);
        }, 4000);
    });

    // File input label update
    const fileInputs = document.querySelectorAll('input[type="file"]');
    fileInputs.forEach(input => {
        input.addEventListener('change', function () {
            const label = this.parentElement.querySelector('.file-input-label');
            if (label && this.files.length > 0) {
                label.textContent = '📎 ' + this.files[0].name;
            }
        });
    });

    // Lightbox
    const lightbox = document.createElement('div');
    lightbox.id = 'lightbox';
    lightbox.innerHTML = `
        <div id="lightbox-backdrop"></div>
        <div id="lightbox-content">
            <img id="lightbox-img" src="" alt="Preview">
            <button id="lightbox-close">&times;</button>
        </div>
    `;
    document.body.appendChild(lightbox);

    const style = document.createElement('style');
    style.textContent = `
        #lightbox {
            display: none;
            position: fixed;
            inset: 0;
            z-index: 9999;
            align-items: center;
            justify-content: center;
        }
        #lightbox.active { display: flex; }
        #lightbox-backdrop {
            position: absolute;
            inset: 0;
            background: rgba(5, 8, 20, 0.92);
            backdrop-filter: blur(8px);
            cursor: pointer;
        }
        #lightbox-content {
            position: relative;
            z-index: 1;
            max-width: 90vw;
            max-height: 88vh;
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 30px 80px rgba(0,0,0,0.7), 0 0 0 1px rgba(57,255,20,0.2);
            animation: lb-in 0.22s ease;
        }
        @keyframes lb-in {
            from { transform: scale(0.9); opacity: 0; }
            to   { transform: scale(1);   opacity: 1; }
        }
        #lightbox-img {
            display: block;
            max-width: 90vw;
            max-height: 88vh;
            object-fit: contain;
            cursor: default;
        }
        #lightbox-close {
            position: absolute;
            top: 10px; right: 12px;
            width: 34px; height: 34px;
            border-radius: 50%;
            border: none;
            background: rgba(10,14,31,0.85);
            color: #eef2ff;
            font-size: 1.3rem;
            line-height: 1;
            cursor: pointer;
            display: flex; align-items: center; justify-content: center;
            transition: background 0.2s;
        }
        #lightbox-close:hover { background: #e11d48; }
        .item-image {
            cursor: zoom-in !important;
            transition: opacity 0.2s;
        }
        .item-image:hover { opacity: 0.85; }
    `;
    document.head.appendChild(style);

    const lbImg = document.getElementById('lightbox-img');
    const lbClose = document.getElementById('lightbox-close');
    const lbBackdrop = document.getElementById('lightbox-backdrop');

    document.querySelectorAll('.item-image').forEach(img => {
        img.addEventListener('click', () => {
            lbImg.src = img.src;
            lightbox.classList.add('active');
            document.body.style.overflow = 'hidden';
        });
    });

    function closeLightbox() {
        lightbox.classList.remove('active');
        document.body.style.overflow = '';
        lbImg.src = '';
    }

    lbClose.addEventListener('click', closeLightbox);
    lbBackdrop.addEventListener('click', closeLightbox);

    document.addEventListener('keydown', e => {
        if (e.key === 'Escape') closeLightbox();
    });
});