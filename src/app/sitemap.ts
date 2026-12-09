import type { MetadataRoute } from 'next';
import {
  houses,
  furniture,
  caterers,
  assistants,
  bookStores,
  tutors,
} from '@/lib/data';

const baseUrl = 'https://newcity.asayman.xyz';

export default function sitemap(): MetadataRoute.Sitemap {
  const lastModified = new Date();

  const staticRoutes = [
    '',
    '/rentals',
    '/furniture',
    '/catering',
    '/assistant',
    '/services',
    '/planner',
    '/student-support',
    '/student-support/book-stores',
    '/student-support/tutors',
  ].map((route) => ({
    url: `${baseUrl}${route}`,
    lastModified,
  }));

  const detailRoutes: MetadataRoute.Sitemap = [
    ...houses.map((house) => ({
      url: `${baseUrl}/rentals/${house.id}`,
      lastModified,
    })),
    ...furniture.map((item) => ({
      url: `${baseUrl}/furniture/${item.id}`,
      lastModified,
    })),
    ...caterers.map((caterer) => ({
      url: `${baseUrl}/catering/${caterer.id}`,
      lastModified,
    })),
    ...assistants.map((assistant) => ({
      url: `${baseUrl}/assistant/${assistant.id}`,
      lastModified,
    })),
    ...bookStores.map((bookStore) => ({
      url: `${baseUrl}/student-support/book-stores/${bookStore.id}`,
      lastModified,
    })),
    ...tutors.map((tutor) => ({
      url: `${baseUrl}/student-support/tutors/${tutor.id}`,
      lastModified,
    })),
  ];

  return [...staticRoutes, ...detailRoutes];
}
