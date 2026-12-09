'use client';

import { useRouter } from 'next/navigation';
import { Hero } from '@/components/hero';
import { CompanyPortfolio } from '@/components/company-portfolio';
import { CustomerReviews } from '@/components/customer-reviews';
import { CtaSection } from '@/components/cta-section';

export default function Home() {
  const router = useRouter();

  return (
    <div className="flex min-h-[calc(100vh-4rem)] flex-col items-center justify-start space-y-16 px-4 py-10 sm:px-6 sm:py-12 lg:px-8 lg:py-16">
      <Hero onCTAClick={() => router.push('/services')} />
      <CompanyPortfolio />
      <CustomerReviews />
      <CtaSection />
    </div>
  );
}
