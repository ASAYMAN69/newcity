
'use client';

import { AssistantList } from '@/components/assistant-list';
import { Button } from '@/components/ui/button';
import { ArrowLeft } from 'lucide-react';
import { useRouter } from 'next/navigation';
import { IndexTemplate } from '@/components/layout/index-template';
import { PageContainer } from '@/components/layout/page-container';

export default function AssistantPage() {
  const router = useRouter();

  return (
    <PageContainer variant="default" spacing="page">
       <Button variant="outline" onClick={() => router.back()} className="mb-6 inline-flex items-center sm:mb-8">
            <ArrowLeft className="mr-2 h-4 w-4" />
            Back
        </Button>
      <IndexTemplate
        container="none"
        title={<>Hire a <span className="text-primary">Local Assistant</span></>}
        description="Get expert help from locals who know the city inside and out. They can help you find the perfect place, negotiate, and settle in smoothly."
      >
        <AssistantList />
      </IndexTemplate>
    </PageContainer>
  );
}
