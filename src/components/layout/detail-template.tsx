import * as React from 'react';
import Link from 'next/link';
import { Card } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { PageContainer } from './page-container';

type DetailTemplateProps = {
  backHref: string;
  backLabel: string;
  mediaLayout?: 'top' | 'side';
  media?: React.ReactNode;
  footer?: React.ReactNode;
  container?: 'narrow' | 'default' | 'wide';
  children: React.ReactNode;
};

/**
 * Detail page anatomy (Skeleton v3): back link, one Card shell,
 * media zone, info children, footer action row.
 * Mobile order: back -> media -> info -> footer.
 * `top`: media (carousel) spans the card, info below.
 * `side`: media is the left column on md+, info right; stacked on mobile.
 */
export function DetailTemplate({
  backHref,
  backLabel,
  mediaLayout = 'top',
  media,
  footer,
  container = 'default',
  children,
}: DetailTemplateProps) {
  return (
    <PageContainer variant={container} spacing="page">
      <Button variant="outline" asChild className="mb-6 inline-flex items-center sm:mb-8">
        <Link href={backHref}>
          <svg
            aria-hidden="true"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
            className="mr-2 h-4 w-4"
          >
            <path d="m12 19-7-7 7-7" />
            <path d="M19 12H5" />
          </svg>
          {backLabel}
        </Link>
      </Button>

      <Card className="overflow-hidden">
        {mediaLayout === 'top' ? (
          <>
            {media}
            {children}
          </>
        ) : (
          <div className="grid md:grid-cols-3">
            <div className="md:col-span-1">{media}</div>
            <div className="md:col-span-2">{children}</div>
          </div>
        )}
        {footer}
      </Card>
    </PageContainer>
  );
}
