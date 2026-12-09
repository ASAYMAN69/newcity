import * as React from 'react';
import { cn } from '@/lib/utils';

/**
 * The shared sticky toolbar shell for every listing surface
 * (search/filter/sort). List components keep their own state and
 * controls; this owns only the bar anatomy that was previously
 * copy-pasted into six list components.
 */
export function FilterBar({
  className,
  children,
}: {
  className?: string;
  children: React.ReactNode;
}) {
  return (
    <div
      className={cn(
        'surface-raised sticky top-16 z-10 mb-8 flex flex-col gap-4 rounded-lg p-4 md:flex-row md:items-center md:justify-between',
        className,
      )}
    >
      {children}
    </div>
  );
}

/** Unified dashed empty state for listing grids. */
export function EmptyState({ children }: { children: React.ReactNode }) {
  return (
    <div className="rounded-lg border border-dashed border-border py-section-sm text-center">
      <p className="text-xl text-muted-foreground">{children}</p>
    </div>
  );
}
