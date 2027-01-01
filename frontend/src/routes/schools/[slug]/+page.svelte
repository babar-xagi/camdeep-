<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { apiGet } from '#lib/api';

	type SchoolDetail = {
		name: string;
		description: string | null;
		city: string;
		state_province: string;
		street_address: string;
		principal_name: string;
		total_students: number;
		website: string | null;
		programs: { grade_level: string; number_of_students: number; program: { name: string; slug: string; skill: string } }[];
		trainers: { name: string; bio: string | null; experience_years: number }[];
	};

	let school = $state<SchoolDetail | null>(null);
	let error = $state('');

	onMount(async () => {
		try {
			school = await apiGet<SchoolDetail>(`/schools/${page.params.slug}`);
		} catch (err) {
			error = err instanceof Error ? err.message : 'School not found.';
		}
	});
</script>

<section class="page page-narrow">
	{#if error}
		<p class="text-red-700">{error}</p>
	{:else if !school}
		<p>Loading school...</p>
	{:else}
		<p class="eyebrow">Active partner</p>
		<h1 class="mt-4 text-5xl md:text-6xl">{school.name}</h1>
		<p class="lede">{school.description}</p>
		<div class="card mt-8 grid gap-3 p-6 md:grid-cols-3">
			<p>{school.street_address}, {school.city}</p>
			<p>Principal: {school.principal_name}</p>
			<p>{school.total_students} students</p>
		</div>
		{#if school.website}
			<a class="btn btn-primary mt-5" href={school.website} target="_blank" rel="noreferrer">Visit website</a>
		{/if}
		<h2 class="mt-12 text-3xl">Active programs</h2>
		<div class="mt-4 space-y-3">
			{#each school.programs as item}
				<a href={`/programs/${item.program.slug}`} class="card card-hover block p-5">
					<p class="font-semibold">{item.program.name}</p>
					<p class="text-sm text-navy/60">Grade {item.grade_level} · {item.program.skill} · {item.number_of_students} students</p>
				</a>
			{/each}
		</div>
		{#if school.trainers.length}
			<h2 class="mt-12 text-3xl">Trainers</h2>
			{#each school.trainers as trainer}
				<div class="mt-4 rounded-[1.5rem] bg-sand p-5">
					<p class="font-semibold">{trainer.name}</p>
					<p class="text-sm text-navy/70">{trainer.experience_years} years · {trainer.bio}</p>
				</div>
			{/each}
		{/if}
	{/if}
</section>
