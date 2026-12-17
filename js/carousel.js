/* Carrossel: rolagem nativa com snap (funciona com toque, mouse e teclado).
   Atributos: data-per (itens visíveis), data-autoplay="5000" (ms), data-loop */
(() => {
  'use strict';
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  class Carousel {
    constructor(el) {
      this.el = el;
      this.viewport = el.querySelector('.carousel__viewport');
      this.track = el.querySelector('.carousel__track');
      this.slides = [...el.querySelectorAll('.carousel__slide')];
      this.prev = el.querySelector('[data-prev]');
      this.next = el.querySelector('[data-next]');
      this.dotsEl = el.querySelector('.carousel__dots');
      this.loop = el.hasAttribute('data-loop');
      this.delay = parseInt(el.dataset.autoplay, 10) || 0;
      this.index = 0;
      this.mouseHovering = false;
      this.focusWithin = false;
      this.stopped = false;
      this.inView = true;
      this.tabVisible = !document.hidden;

      if (!this.slides.length || !this.viewport || !this.track) return;

      this.measure();
      this.bind();
      this.update();
      if (this.delay && !reduceMotion.matches) this.startAutoplay();
    }

    measure() {
      const cs = getComputedStyle(this.el);
      this.per = Math.max(1, parseInt(cs.getPropertyValue('--per'), 10) || 1);
      this.gap = parseFloat(getComputedStyle(this.track).columnGap) || 0;
      const slideWidth = this.slides[0].offsetWidth;
      this.step = slideWidth > 0 ? slideWidth + this.gap : 0;
      this.max = Math.max(0, this.slides.length - this.per);
      const pages = this.max + 1;
      this.el.toggleAttribute('data-static', pages <= 1);
      if (this.dotsEl && this.dotsEl.children.length !== pages) this.buildDots(pages);
    }

    buildDots(pages) {
      this.dotsEl.textContent = '';
      for (let i = 0; i < pages; i++) {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'carousel__dot';
        b.setAttribute('aria-label', `Ir para o slide ${i + 1}`);
        b.addEventListener('click', () => { this.interact(); this.goTo(i); });
        this.dotsEl.appendChild(b);
      }
    }

    goTo(i) {
      this.index = Math.min(this.max, Math.max(0, i));
      if (this.step) {
        this.viewport.scrollTo({ left: this.index * this.step, behavior: reduceMotion.matches ? 'auto' : 'smooth' });
      }
      this.update();
    }

    move(dir) {
      const n = this.index + dir;
      if (this.loop) this.goTo(n > this.max ? 0 : n < 0 ? this.max : n);
      else this.goTo(n);
    }

    update() {
      this.dotsEl?.querySelectorAll('.carousel__dot').forEach((d, k) => {
        if (k === this.index) d.setAttribute('aria-current', 'true');
        else d.removeAttribute('aria-current');
      });
      if (this.prev) this.prev.disabled = !this.loop && this.index <= 0;
      if (this.next) this.next.disabled = !this.loop && this.index >= this.max;
    }

    interact() { this.stopped = true; this.stopAutoplay(); }

    bind() {
      this.prev?.addEventListener('click', () => { this.interact(); this.move(-1); });
      this.next?.addEventListener('click', () => { this.interact(); this.move(1); });

      // Sincroniza o índice quando o usuário arrasta ou rola
      let raf = 0;
      this.viewport.addEventListener('scroll', () => {
        cancelAnimationFrame(raf);
        raf = requestAnimationFrame(() => {
          if (!this.step) return;
          const i = Math.min(this.max, Math.max(0, Math.round(this.viewport.scrollLeft / this.step)));
          if (i !== this.index) { this.index = i; this.update(); }
        });
      }, { passive: true });

      // Setas do teclado no carrossel focado
      this.viewport.addEventListener('keydown', e => {
        if (e.key === 'ArrowRight') { e.preventDefault(); this.interact(); this.move(1); }
        if (e.key === 'ArrowLeft')  { e.preventDefault(); this.interact(); this.move(-1); }
      });

      // Reage a mudanças de largura (girar tela, redimensionar)
      let last = this.viewport.clientWidth;
      new ResizeObserver(() => {
        if (this.viewport.clientWidth === last) return;
        last = this.viewport.clientWidth;
        this.measure();
        this.viewport.scrollTo({ left: Math.min(this.index, this.max) * this.step, behavior: 'auto' });
        this.update();
      }).observe(this.viewport);

      if (this.delay) {
        // Pausa ao passar o mouse / focar (estados independentes); interrompe apenas em gesto horizontal real
        this.el.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') this.mouseHovering = true; });
        this.el.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') this.mouseHovering = false; });
        this.el.addEventListener('focusin', () => { this.focusWithin = true; });
        this.el.addEventListener('focusout', e => {
          if (!e.relatedTarget || !this.el.contains(e.relatedTarget)) this.focusWithin = false;
        });

        let touchX = 0;
        let touchY = 0;
        this.viewport.addEventListener('touchstart', e => {
          const t = e.touches[0];
          if (!t) return;
          touchX = t.clientX;
          touchY = t.clientY;
        }, { passive: true });
        this.viewport.addEventListener('touchmove', e => {
          const t = e.touches[0];
          if (!t) return;
          const dx = Math.abs(t.clientX - touchX);
          const dy = Math.abs(t.clientY - touchY);
          if (dx > 12 && dx > dy) this.interact();
        }, { passive: true });
        this.viewport.addEventListener('wheel', e => {
          if (Math.abs(e.deltaX) > 2 && Math.abs(e.deltaX) > Math.abs(e.deltaY)) this.interact();
        }, { passive: true });

        document.addEventListener('visibilitychange', () => { this.tabVisible = !document.hidden; });
        new IntersectionObserver(([en]) => { this.inView = en.isIntersecting; }, { threshold: .4 }).observe(this.el);
        reduceMotion.addEventListener('change', e => {
          if (e.matches) this.stopAutoplay();
          else if (!this.stopped) this.startAutoplay();
        });
      }
    }

    startAutoplay() {
      this.stopAutoplay();
      this.timer = setInterval(() => {
        if (this.stopped || this.mouseHovering || this.focusWithin || !this.inView || !this.tabVisible) return;
        this.move(1);
      }, this.delay);
    }
    stopAutoplay() { clearInterval(this.timer); }
  }

  document.querySelectorAll('[data-carousel]').forEach(el => new Carousel(el));
})();
