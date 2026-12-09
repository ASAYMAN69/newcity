import * as React from 'react';
import Image from 'next/image';
import Link from 'next/link';
import { Star } from 'lucide-react';
import { Card } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { cn } from '@/lib/utils';

/**
 * Shared card base (Skeleton v3). All six entity cards compose
 * EntityCardLink + ListingCard + a media figure + their own fields.
 * Hover contract: border deepens to primary (motion-fast), media
 * zooms motion-safe only. No shadow, no lift.
 */

const cardLinkClasses =
  'block group h-full rounded-lg focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background';

export function EntityCardLink({
  href,
  ariaLabel,
  children,
}: {
  href: string;
  ariaLabel?: string;
  children: React.ReactNode;
}) {
  return (
    <Link href={href} className={cardLinkClasses} aria-label={ariaLabel}>
      {children}
    </Link>
  );
}

export function ListingCard({
  className,
  onClick,
  children,
}: {
  className?: string;
  onClick?: () => void;
  children: React.ReactNode;
}) {
  return (
    <Card
      onClick={onClick}
      className={cn(
        'flex h-full flex-col overflow-hidden transition-colors duration-motion-fast ease-expo group-hover:border-primary',
        className,
      )}
    >
      {children}
    </Card>
  );
}

export function MediaFigure({
  src,
  alt,
  imageHint,
}: {
  src: string;
  alt: string;
  imageHint?: string;
}) {
  return (
    <div className="relative aspect-video">
      <Image
        src={src}
        alt={alt}
        fill
        className="object-cover transition-transform duration-motion-slow ease-expo motion-safe:group-hover:scale-105 motion-reduce:transform-none"
        data-ai-hint={imageHint}
      />
    </div>
  );
}

export function AvatarFigure({
  src,
  alt,
  imageHint,
}: {
  src: string;
  alt: string;
  imageHint?: string;
}) {
  return (
    <div className="relative mx-auto h-32 w-32 overflow-hidden rounded-full border-4 border-primary/20">
      <Image
        src={src}
        alt={alt}
        fill
        className="object-cover transition-transform duration-motion-slow ease-expo motion-safe:group-hover:scale-105 motion-reduce:transform-none"
        data-ai-hint={imageHint}
      />
    </div>
  );
}

/** Star + numeric rating badge used in card footers. */
export function RatingBadge({
  rating,
  ariaLabel,
  className,
}: {
  rating: number;
  ariaLabel?: string;
  className?: string;
}) {
  return (
    <Badge
      variant="secondary"
      className={cn('flex items-center gap-1', className)}
      aria-label={ariaLabel}
    >
      <Star aria-hidden="true" className="h-4 w-4 fill-accent text-accent" />
      <span>{rating.toFixed(1)}</span>
    </Badge>
  );
}

/** Five-star row (reviews). Accessible label carries the rating. */
export function StarRow({ rating }: { rating: number }) {
  return (
    <div className="mt-1 flex items-center gap-0.5" role="img" aria-label={`Rated ${rating} out of 5`}>
      {Array.from({ length: 5 }).map((_, i) => (
        <Star
          aria-hidden="true"
          key={i}
          className={cn(
            'h-5 w-5',
            i < rating ? 'fill-accent text-accent' : 'text-muted-foreground/30',
          )}
        />
      ))}
    </div>
  );
}

/** Warm sand icon square; turns solid primary on group hover. */
export function IconChip({
  icon: Icon,
  className,
}: {
  icon: React.ElementType;
  className?: string;
}) {
  return (
    <div
      className={cn(
        'mb-4 rounded-lg bg-secondary p-4 transition-colors duration-motion-fast ease-expo group-hover:bg-primary',
        className,
      )}
    >
      <Icon
        aria-hidden="true"
        className="h-8 w-8 text-primary transition-colors duration-motion-fast ease-expo group-hover:text-primary-foreground"
      />
    </div>
  );
}
