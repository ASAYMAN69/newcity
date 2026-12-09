import { Button } from '@/components/ui/button';
import { MoveRight } from 'lucide-react';
import Image from 'next/image';
import { Section } from './layout/section';

type HeroProps = {
  onCTAClick: () => void;
};

export function Hero({ onCTAClick }: HeroProps) {
  return (
    <Section spacing="lg" className="relative overflow-hidden">
      <div className="grid items-center gap-12 lg:grid-cols-12">
        <div className="text-left lg:col-span-6">
            <h1 className="text-balance text-display tracking-tight text-foreground">
            Travelling to a New city?{' '}
            <span className="text-primary underline decoration-accent decoration-[0.1em] underline-offset-[0.22em]">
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
                className="px-8 py-6 text-lg  transition-transform duration-motion ease-expo motion-safe:hover:scale-[1.03] motion-reduce:transform-none"
                onClick={onCTAClick}
            >
                Let&apos;s move in <MoveRight className="ml-2 h-5 w-5" />
            </Button>
            </div>
        </div>
        <div className="group relative order-first h-80 w-full overflow-hidden rounded-lg border border-border lg:order-last lg:col-span-6 lg:h-full lg:min-h-[28rem]">
            <Image
                src="/images/hero.webp"
                alt="Happy people moving to a new city"
                fill
                className="object-cover transition-transform duration-motion-slow ease-expo motion-safe:group-hover:scale-105 motion-reduce:transform-none"
                data-ai-hint="people moving city"
            />
        </div>
      </div>
    </Section>
  );
}
