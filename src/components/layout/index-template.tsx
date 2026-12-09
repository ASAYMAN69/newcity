import * as React from 'react';
import { PageContainer } from './page-container';
import { SectionHeader } from './section';

type IndexTemplateProps = {
  title: React.ReactNode;
  description?: React.ReactNode;
  actions?: React.ReactNode;
  toolbar?: React.ReactNode;
  container?: 'narrow' | 'default' | 'wide' | 'none';
  children: React.ReactNode;
};

/**
 * Index page anatomy (Skeleton v3): page container, H1 header band,
 * optional toolbar slot, then the listing region. Stateful list
 * components compose FilterBar + grid + EmptyState inside children.
 */
export function IndexTemplate({
  title,
  description,
  actions,
  toolbar,
  container = 'wide',
  children,
}: IndexTemplateProps) {
  const body = (
    <>
      <SectionHeader as="h1" title={title} description={description} actions={actions} />
      {toolbar}
      {children}
    </>
  );

  if (container === 'none') {
    return body;
  }

  return (
    <PageContainer variant={container} spacing="page">
      {body}
    </PageContainer>
  );
}
