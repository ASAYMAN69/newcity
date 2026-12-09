'use client';

import { useRouter } from 'next/navigation';
import { Hero } from '@/components/hero';
import { CompanyPortfolio } from '@/components/company-portfolio';
import { CustomerReviews } from '@/components/customer-reviews';
import { CtaSection } from '@/components/cta-section';

export default function Home() {
  const router = useRouter();

  return (
    <>
      <Hero onCTAClick={() => router.push('/services')} />
      <CompanyPortfolio />
      <CustomerReviews />
      <CtaSection />
    </>
  );
}
