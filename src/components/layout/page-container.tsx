import * as React from 'react';
import { cn } from '@/lib/utils';

type PageContainerProps = React.HTMLAttributes<HTMLDivElement> & {
  variant?: 'narrow' | 'default' | 'wide' | 'full';
  spacing?: 'page' | 'none';
};

const variantClasses = {
  narrow: 'max-w-shell-narrow',
  default: 'max-w-shell-default',
  wide: 'max-w-shell-wide',
  full: 'max-w-none',
} as const;

/**
 * The single container system (Skeleton v3). Every page and section
 * measures itself against one of these widths; horizontal padding
 * lives here only. `spacing="page"` adds the page vertical tier.
 */
export function PageContainer({
  variant = 'wide',
  spacing = 'none',
  className,
  children,
  ...props
}: PageContainerProps) {
  return (
    <div
      className={cn(
        'mx-auto w-full px-4 sm:px-6',
        variantClasses[variant],
        spacing === 'page' && 'py-section-sm sm:py-section',
        className,
      )}
      {...props}
    >
      {children}
    </div>
  );
}
