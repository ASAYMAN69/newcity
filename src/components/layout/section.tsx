import * as React from 'react';
import { cn } from '@/lib/utils';
import { PageContainer } from './page-container';

type SectionTier = 'base' | 'inset' | 'brand';
type SectionSpacing = 'sm' | 'md' | 'lg' | 'none';

const tierClasses: Record<SectionTier, string> = {
  base: '',
  inset: 'surface-inset',
  brand: 'surface-brand',
};

const spacingClasses: Record<SectionSpacing, string> = {
  sm: 'py-section-sm',
  md: 'py-section',
  lg: 'py-section-lg',
  none: '',
};

type SectionProps = React.HTMLAttributes<HTMLElement> & {
  tier?: SectionTier;
  spacing?: SectionSpacing;
  container?: 'narrow' | 'default' | 'wide' | 'full';
};

/**
 * A page band with an explicit surface tier and spacing tier.
 * Owns its container; children should be SectionHeader + content.
 */
export function Section({
  tier = 'base',
  spacing = 'md',
  container = 'wide',
  className,
  children,
  ...props
}: SectionProps) {
  return (
    <section className={cn('scroll-mt-24', tierClasses[tier], className)} {...props}>
      <PageContainer variant={container} className={spacingClasses[spacing]}>
        {children}
      </PageContainer>
    </section>
  );
}

type SectionHeaderProps = {
  title: React.ReactNode;
  description?: React.ReactNode;
  actions?: React.ReactNode;
  align?: 'left' | 'center';
  as?: 'h1' | 'h2';
  className?: string;
};

/**
 * Title/description/actions slots for a section or page band.
 * Description is capped at 65ch. No eyebrow grammar by design.
 */
export function SectionHeader({
  title,
  description,
  actions,
  align = 'center',
  as: Heading = 'h2',
  className,
}: SectionHeaderProps) {
  const centered = align === 'center';
  return (
    <div className={cn('mb-12', centered && 'text-center', className)}>
      <Heading
        className={cn(
          'text-balance tracking-tight text-foreground',
          Heading === 'h1' ? 'text-h-page' : 'text-h-section',
        )}
      >
        {title}
      </Heading>
      {description ? (
        <p
          className={cn(
            'mt-4 max-w-[65ch] text-pretty leading-relaxed text-muted-foreground',
            centered && 'mx-auto',
          )}
        >
          {description}
        </p>
      ) : null}
      {actions ? <div className="mt-6">{actions}</div> : null}
    </div>
  );
}
