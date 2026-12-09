import { Button } from '@/components/ui/button';
import { MoveRight } from 'lucide-react';
import Image from 'next/image';

type HeroProps = {
  onCTAClick: () => void;
};

export function Hero({ onCTAClick }: HeroProps) {
  return (
    <section className="relative w-full overflow-hidden">
      <div aria-hidden="true" className="pointer-events-none absolute inset-0 bg-[radial-gradient(70rem_34rem_at_80%_-10%,hsl(var(--primary)/0.07),transparent_70%),radial-gradient(50rem_24rem_at_0%_110%,hsl(var(--accent)/0.05),transparent_70%)]" />
      <div className="container relative mx-auto grid items-center gap-12 py-16 sm:py-20 lg:grid-cols-2 lg:py-28">
        <div className="text-left">
            <h1 className="text-balance text-4xl font-extrabold leading-[1.05] tracking-tight text-foreground sm:text-5xl md:text-6xl lg:text-7xl">
            Travelling to a New city?{' '}
            <span className="bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
                New City
            </span>{' '}
            is with you
            </h1>
            <p className="mt-6 max-w-2xl text-pretty text-lg leading-relaxed text-muted-foreground md:text-xl">
            We streamline your move, connecting you with essential services to make you feel at home, faster.
            </p>
            <div className="mt-10">
            <Button
                size="lg"
                className="px-8 py-6 text-lg shadow-lg transition-transform duration-300 motion-safe:hover:scale-[1.03] motion-reduce:transform-none"
                onClick={onCTAClick}
            >
                Let&apos;s move in <MoveRight className="ml-2 h-5 w-5" />
            </Button>
            </div>
        </div>
        <div className="group relative order-first h-80 w-full overflow-hidden rounded-3xl shadow-2xl ring-1 ring-border/60 lg:order-last lg:h-full lg:min-h-[28rem]">
            <Image
                src="https://picsum.photos/seed/hero/800/600"
                alt="Happy people moving to a new city"
                fill
                className="object-cover transition-transform duration-500 motion-safe:group-hover:scale-105 motion-reduce:transform-none"
                data-ai-hint="people moving city"
            />
            <div aria-hidden="true" className="absolute inset-0 bg-gradient-to-t from-primary/25 via-transparent to-transparent"></div>
        </div>
      </div>
    </section>
  );
}
